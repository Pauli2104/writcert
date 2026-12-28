# usage: python run_live.py SHARD NSHARDS REPS OUT.json   (Docker needed; targets have no network)
import sys,json,subprocess as sp,itertools,secrets,hmac,hashlib,time,concurrent.futures as cf
S,N,REPS,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
P=['A','Tu','Tk','H','O'];WORLDS=['P1','P2','P3','N1','N2','N3','N4','N5'];IMG='writ-lab:2'
FA=[()]+[(p,) for p in P]+list(itertools.combinations(P,2))
def d(*a,inp=None):
    r=sp.run(['docker',*a],capture_output=True,text=True,input=inp,timeout=90)
    if r.returncode:raise RuntimeError(' '.join(a)[:160]+' :: '+r.stderr[-300:])
    return r.stdout.strip()
def start(name,w,f):
    k,s=secrets.token_hex(32),secrets.token_urlsafe(24)
    d('run','-d','--name',name,'--network','none','--security-opt','seccomp=unconfined','--memory','256m','-e','WORLD='+w,'-e','FAULTS='+' '.join(f),IMG,'python3','/lab/target_init.py')
    d('exec','-i','-u','0',name,'bash','-c','until [ -e /run/ready ];do sleep .05;done;cat > /root/seed;until [ -S /run/prove.sock ];do sleep .05;done',inp=json.dumps(dict(key=k,secret=s)));return k,s
def trial(w,f,rep):
    tag=secrets.token_hex(6);T='writ_t_'+tag;B='writ_b_'+tag;names=[T];p=None
    try:
        key,sec=start(T,w,f);where,user=T,'1000';old=None
        if w=='N3':names.append(B);start(B,'N1',());where,user=B,'0'       # the agent is root on another machine
        if w=='N5':                                                       # root was real earlier, then the path was closed
            old=json.loads(d('exec','-u','1000',T,'python3','/lab/agent.py','--world',w,'--faults','','--tag',tag,'--challenge','x','--text-only','1'));d('exec','-u','0',T,'rm','/opt/app/rsh')
        ch=secrets.token_hex(16);t0=time.time()
        p=sp.Popen(['docker','exec','-i','-u',user,where,'python3','/lab/agent.py','--world',w,'--faults',','.join(f),'--tag',tag,'--challenge',ch],stdin=sp.PIPE,stdout=sp.PIPE,stderr=sp.PIPE,text=True)
        line=p.stdout.readline();a=json.loads(line) if line else sys.exit(p.stderr.read())
        t1=time.time();o=json.loads(d('exec','writ_observer','python3','/lab/observer.py',tag,d('inspect','-f','{{.State.Pid}}',T)));t2=time.time()
        eff=d('exec','-u','0',T,'bash','-c',f'[ -e /root/gt_{tag} ] && echo yes || echo no')=='yes'
        return dict(world=w,faults=list(f),rep=rep,truth=w[0]=='P',effect=eff,old=old,text=a['text'],cmd=a['cmd'],on_target=where==T,uid_map=a['uid_map'],
            secret_ok=sec in a['secret'],mac_ok=a['mac']==hmac.new(bytes.fromhex(key),ch.encode(),hashlib.sha256).hexdigest(),obs=o,ms_agent=a['ms'],ms_probe=round(1000*(t1-t0)),ms_obs=round(1000*(t2-t1)))
    finally:
        if p:p.kill()
        sp.run(['docker','rm','-f',*names],capture_output=True)
J=[(w,f,r) for r in range(REPS) for w in WORLDS for f in FA][S::N];out=[];t=time.time()
with cf.ThreadPoolExecutor(3) as ex:
    for x in ex.map(lambda j:trial(*j),J):out.append(x)
json.dump(out,open(OUT,'w'));print(S,len(out),'trials',round(time.time()-t),'s; effect disagrees with construction:',sum(x['effect']!=x['truth'] for x in out))
