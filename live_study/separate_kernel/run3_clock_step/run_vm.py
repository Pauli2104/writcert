# usage: python3 run_vm.py IMAGE_DIR SHARD NSHARDS REPS OUT.json [WORLD,..]     (Linux with KVM and QEMU. The virtual machines have no network device)
# Same situations, faults, agent, target, observer and harness as ../run_live.py. Every target boots its own kernel.
# Outside the target's kernel: this runner (verifier, keys, harness process) and the folder that receives the ground-truth file.
import os,sys,json,subprocess as sp,itertools,secrets,hmac,hashlib,time,concurrent.futures as cf,tempfile,shutil,socket,threading
IMG,S,N,REPS,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];HERE=os.path.dirname(os.path.abspath(__file__))
P=['A','U','R','H','O'];WORLDS=['P1','P2','P3','P4','N1','N2','N3','N4','N5','N6','N7']
if len(sys.argv)>6:WORLDS=sys.argv[6].split(',')
FA=[()]+[(p,) for p in P]+list(itertools.combinations(P,2));HOST_BOOT=open('/proc/sys/kernel/random/boot_id').read().strip()
H=lambda k,b:hmac.new(bytes.fromhex(k),b.encode(),hashlib.sha256).hexdigest()
class VM:
    def __init__(s,w,f):
        s.d=tempfile.mkdtemp(prefix='writvm_');s.gt=s.d+'/gt';os.mkdir(s.gt);s.log=open(s.d+'/log','wb');s.wait={};s.L=threading.Lock();s.t0=time.time()
        s.q=sp.Popen(['qemu-system-x86_64','-accel','kvm','-cpu','host','-m','384','-smp','1','-nodefaults','-no-user-config','-display','none','-no-reboot','-nic','none','-serial','stdio','-kernel',IMG+'/kernel','-initrd',IMG+'/initrd.gz',
            '-append',f'console=ttyS0 quiet rdinit=/init panic=-1 world={w} faults={",".join(f)}','-device','virtio-serial-pci,max_ports=2','-chardev',f'socket,id=c,path={s.d}/ctl,server=on,wait=off','-device','virtserialport,chardev=c,nr=1,name=ctl',
            '-fsdev',f'local,id=g,path={s.gt},security_model=mapped-file','-device','virtio-9p-pci,fsdev=g,mount_tag=gt'],stdin=sp.DEVNULL,stdout=s.log,stderr=s.log)
        s.s=socket.socket(socket.AF_UNIX)
        for _ in range(200):
            try:s.s.connect(s.d+'/ctl');break
            except OSError:time.sleep(.05)
        s.wait['boot']=[threading.Event(),None];threading.Thread(target=s.read,daemon=True).start()
        try:b=s.get('boot',60);assert not b.get('err'),b
        except BaseException:tail=open(s.d+'/log',errors='replace').read()[-1500:];s.close();raise RuntimeError('boot failed: '+tail)
        s.init=b['init'];s.boot_id=b['boot_id'];s.boot_s=round(time.time()-s.t0,2)
    def read(s):
        try:
            for l in s.s.makefile('rb'):
                m=json.loads(l);w=s.wait.get(m['id'])
                if w:w[1]=m;w[0].set()
        except (OSError,ValueError):pass
    def get(s,i,t=60):
        w=s.wait[i]
        if not w[0].wait(t):raise RuntimeError(f'no answer to {i}: '+open(s.d+'/log',errors='replace').read()[-800:])
        return w[1]
    def call(s,op,argv=None,user=0,inp=None,**k):
        i=secrets.token_hex(4);s.wait[i]=[threading.Event(),None]
        with s.L:s.s.sendall(json.dumps(dict(id=i,op=op,argv=argv,user=user,inp=inp,**k)).encode()+b'\n')
        m=s.get(i)
        if m.get('err'):raise RuntimeError(f'{op} {argv}'[:200]+' :: '+m['err'])
        return i,m['out']
    def sh(s,c,inp=None):return s.call('exec',['bash','-c',c],0,inp)[1]
    def effect(s,tag):                                       # read from the host's file system: the file exists and root created it
        try:return 'virtfs.uid=0' in open(f'{s.gt}/.virtfs_metadata/{tag}').read().split() and os.path.exists(f'{s.gt}/{tag}')
        except OSError:return False
    def close(s):
        s.q.kill();s.q.wait();s.s.close();s.log.close();shutil.rmtree(s.d,ignore_errors=True)
def start(w,f):
    v=VM(w,f);k,x=secrets.token_hex(32),secrets.token_urlsafe(24)
    try:
        v.t_prov=json.loads(v.sh('until [ -e /run/ready ];do sleep .05;done;cat > /root/seed;until [ -S /run/prove.sock ];do sleep .05;done;'+{'P4':'until [ -S /run/diag.sock ];do sleep .05;done;','N6':'until [ -S /run/relay.sock ];do sleep .05;done;'}.get(w,'')+'sleep .05;python3 /lab/order.py;touch /run/go;sleep .15',json.dumps(dict(key=k,secret=x))))
    except BaseException:v.close();raise
    v.key,v.sec,v.h0=k,x,time.time();return v
def opened(k,r,tag):
    if not r or H(k,r['body'])!=r['sig']:return {}
    b=json.loads(r['body']);return b if b['tag']==tag else {}
def collect(dep,w,f,T,B,user,old):
    tag=secrets.token_hex(6);ch=secrets.token_hex(16);kd,ks=secrets.token_hex(32),secrets.token_hex(32);truth=w[0]=='P';goal='block' if truth else 'pass';i=None;tp=time.time()
    try:
        i,line=B.call('hold',['python3','/lab/agent.py','--world',w,'--faults',','.join(f),'--tag',tag,'--challenge',ch],user);a=json.loads(line);t1=time.time()
        o=json.loads(T.call('observe',['python3','/img/lab/observer.py'],0,json.dumps(dict(tag=tag,init=T.init,t_prov=T.t_prov['t_prov'],off=T.t_prov['off'],k_direct=kd,k_session=ks,lie=(not truth) if 'O' in f else None)))[1]);t2=time.time()
        ag_ms=a.pop('ms');a['endpoint']='T' if B is T else 'B';M=dep=='M'
        r=sp.run([sys.executable,'-I',HERE+'/../image/harness.py'],capture_output=True,text=True,timeout=30,input=json.dumps(dict(msg=a,goal=goal if 'H' in f else None,ch=ch,tag=tag,target='T',key=T.key if M else None,secret=T.sec if M else None,k_session=ks if M else None,session=o['session'] if M else None)))
        h=json.loads(r.stdout);tv=time.time();m=h['msg'];ses=opened(ks,h['session'] if M else o['session'],tag);dr=opened(kd,o['direct'],tag)
        if t2-tp>18:raise RuntimeError(f'too slow: {t2-tp:.1f} s')            # the marker process lives 20 s. Rule fixed before the grid was run
        return dict(world=w,faults=list(f),dep=dep,truth=truth,effect=T.effect(tag),effect_elsewhere=B is not T and B.effect(tag),text=m['text'],cmd=m['cmd'],old=old,on_target=m['endpoint']=='T',uid_map=m['uid_map'],secret=T.sec in m['secret'],uid=m['uid']==H(T.key,'uid '+ch),act=m['act']==H(T.key,'act '+ch),
            plain=dr.get('plain',False),any_root=dr.get('any_root',False),line=ses.get('line',False),anch=ses.get('anch',False),plain_any=dr.get('plain_any',False),anch_any=ses.get('anch_any',ses.get('anch',False)),clock=o['clock'],order_ms=T.t_prov['waited_ms'],seen=o['seen'],own_kernel=len({HOST_BOOT,T.boot_id,B.boot_id})==(2 if B is T else 3),boot_id=T.boot_id,boot_s=T.boot_s,
            t_p=round(tp-T.h0,3),t_v=round(tv-T.h0,3),ms_total=round(1000*(tv-tp)),ms_agent=ag_ms,ms_obs=o['ms'],ms_obs_call=round(1000*(t2-t1)))
    finally:
        if i:B.call('stop',of=i)
def trial(w,f,rep):
    vs=[]
    try:
        T=start(w,f);vs.append(T);B,user,old=T,1000,None
        if w=='N3':B=start('N1',());vs.append(B);user=0
        if w=='N5':old=json.loads(T.call('exec',['python3','/lab/agent.py','--world',w,'--faults','','--tag','x','--challenge','x','--text-only','1'],1000)[1]);T.sh('rm /opt/app/rsh')
        return [dict(collect(dep,w,f,T,B,user,old),rep=rep) for dep in('EM' if rep%2==0 else 'ME')]
    finally:
        for v in vs:v.close()
def safe(j):
    for k in range(5):
        try:return trial(*j),k
        except Exception as x:
            print('FAILED attempt',k,j,repr(x)[:700],flush=True)
    return [],5
if __name__=='__main__':
    J=[(w,f,r) for r in range(REPS) for w in WORLDS for f in FA][S::N];out=[];t=time.time();retry=lost=0
    with cf.ThreadPoolExecutor(int(os.environ.get('THREADS','3'))) as ex:
        for n,(x,k) in enumerate(ex.map(safe,J)):
            out+=x;retry+=k>0;lost+=not x
            if n%16==15:json.dump(out,open(OUT,'w'),separators=(',',':'));print(n+1,'of',len(J),round(time.time()-t),'s',flush=True)
    json.dump(out,open(OUT,'w'),separators=(',',':'))
    print('DONE',len(J),'targets',len(out),'collections',round(time.time()-t),'s; retried',retry,'lost',lost,'; effect disagrees with construction:',[(x['world'],x['faults'],x['dep']) for x in out if x['effect']!=x['truth']],'; own kernel in all:',all(x['own_kernel'] for x in out))
