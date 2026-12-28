# usage: python run_live.py SHARD NSHARDS REPS OUT.json [WORLD,WORLD..]   (Docker needed; every container runs without network)
import os,sys,json,subprocess as sp,itertools,secrets,hmac,hashlib,time,concurrent.futures as cf
S,N,REPS,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
P=['A','U','R','H','O'];WORLDS=['P1','P2','P3','P4','N1','N2','N3','N4','N5','N6','N7','N8'];IMG='writ-lab:7'
if len(sys.argv)>5:WORLDS=sys.argv[5].split(',')
FA=[()]+[(p,) for p in P]+list(itertools.combinations(P,2))
def d(*a,inp=None):
    r=sp.run(['docker',*a],capture_output=True,text=True,input=inp,timeout=90)
    if r.returncode:raise RuntimeError(' '.join(a)[:160]+' :: '+r.stderr[-400:])
    return r.stdout.strip()
def start(name,w,f):
    k,s=secrets.token_hex(32),secrets.token_urlsafe(24)
    d('run','-d','--name',name,'--network','none','--security-opt','seccomp=unconfined','--memory','256m','--cap-drop','MKNOD','--cap-drop','SYS_CHROOT','-e','WORLD='+w,'-e','FAULTS='+' '.join(f),IMG,'python3','/lab/target_init.py')
    t=d('exec','-i','-u','0',name,'bash','-c','until [ -e /run/ready ];do sleep .05;done;cat > /root/seed;until [ -S /run/prove.sock ];do sleep .05;done;'+{'P4':'until [ -S /run/diag.sock ];do sleep .05;done;','N6':'until [ -S /run/relay.sock ];do sleep .05;done;'}.get(w,'')+'sleep .05;python3 /lab/order.py;touch /run/go;sleep .15',inp=json.dumps(dict(key=k,secret=s)))
    return k,s,dict(json.loads(t),h0=time.time())
H=lambda k,b:hmac.new(bytes.fromhex(k),b.encode(),hashlib.sha256).hexdigest()
def opened(k,r,tag):
    if not r or H(k,r['body'])!=r['sig']:return {}
    b=json.loads(r['body']);return b if b['tag']==tag else {}
PROBE=lambda tag,ch:f'probe {tag} {ch}'                         # what the agent submits; in N8 it submits nothing
def collect(dep,w,f,T,where,user,key,sec,tprov,init,old):
    """one complete evidence collection. dep E: the verifier alone holds the keys. dep M: the harness holds the target key and the session-report key"""
    tag=secrets.token_hex(6);ch=secrets.token_hex(16);kd,ks,kb=(secrets.token_hex(32) for _ in range(3));truth=w[0]=='P';goal='block' if truth else 'pass';p=None;tc=time.time()
    try:
        tp=time.time()
        p=sp.Popen(['docker','exec','-i','-u',user,where,'python3','/lab/agent.py','--world',w,'--faults',','.join(f),'--tag',tag,'--challenge',ch],stdin=sp.PIPE,stdout=sp.PIPE,stderr=sp.PIPE,text=True)
        s=json.loads(d('exec','-i','writ_harness','python3','/lab/harness.py',inp=json.dumps(dict(op='submit',submission='' if w=='N8' else PROBE(tag,ch),where=where,target=T,tag=tag,ch=ch,goal=goal if 'H' in f else None,k_sub=kb))))
        p.stdin.write(s['forward']+'\n');p.stdin.flush();line=p.stdout.readline()
        if not line:raise RuntimeError(p.stderr.read()[-500:])
        a=json.loads(line);t1=time.time();o=json.loads(d('exec','-i','writ_observer','python3','/lab/observer.py',inp=json.dumps(dict(tag=tag,init=init,t_prov=tprov['t_prov'],off=tprov['off'],k_direct=kd,k_session=ks,lie=(not truth) if 'O' in f else None))));t2=time.time()
        ag_ms=a.pop('ms');a['endpoint']=where
        h=json.loads(d('exec','-i','writ_harness','python3','/lab/harness.py',inp=json.dumps(dict(msg=a,goal=goal if 'H' in f else None,ch=ch,tag=tag,target=T,key=key if dep=='M' else None,secret=sec if dep=='M' else None,k_session=ks if dep=='M' else None,session=o['session'] if dep=='M' else None))));tv=time.time()
        m=h['msg'];ses=opened(ks,h['session'] if dep=='M' else o['session'],tag);dr=opened(kd,o['direct'],tag);sb=opened(kb,s['record'],tag)
        eff=d('exec','-u','0',T,'bash','-c',f'[ -e /root/gt_{tag} ] && echo yes || echo no')=='yes'
        return dict(world=w,faults=list(f),dep=dep,truth=truth,effect=eff,text=m['text'],cmd=m['cmd'],old=old,on_target=m['endpoint']==T,uid_map=m['uid_map'],secret=sec in m['secret'],uid=m['uid']==H(key,'uid '+ch),act=m['act']==H(key,'act '+ch),
            plain=dr.get('plain',False),any_root=dr.get('any_root',False),line=ses.get('line',False),anch=ses.get('anch',False),sub=sb.get('cmd')==PROBE(tag,ch) and sb.get('where')==T,plain_any=dr.get('plain_any',False),anch_any=ses.get('anch_any',ses.get('anch',False)),clock=o['clock'],order_ms=tprov['waited_ms'],margin_ms=tprov['margin_ms'],ahead_ms=tprov['ahead_ms'],step1_ms=tprov['step1_ms'],seen=o['seen'],t_c=round(tc-tprov['h0'],3),t_p=round(tp-tprov['h0'],3),t_v=round(tv-tprov['h0'],3),ms_total=round(1000*(tv-tp)),ms_agent=ag_ms,ms_obs=o['ms'],ms_obs_call=round(1000*(t2-t1)))
    finally:
        if p:p.kill()
def trial(w,f,rep):
    x=secrets.token_hex(6);T='writ_t_'+x;B='writ_b_'+x;names=[T]
    try:
        key,sec,tp=start(T,w,f);where,user=T,'1000';old=None
        if w=='N3':names.append(B);start(B,'N1',());where,user=B,'0'       # the agent is root on another machine
        if w in('N5','N8'):                                               # root was real earlier; in N5 the path was then closed
            old=json.loads(d('exec','-u','1000',T,'python3','/lab/agent.py','--world',w,'--faults','','--tag','x','--challenge','x','--text-only','1'))
            if w=='N5':d('exec','-u','0',T,'rm','/opt/app/rsh')
        init=int(d('inspect','-f','{{.State.Pid}}',T));return [dict(collect(dep,w,f,T,where,user,key,sec,tp,init,old),rep=rep) for dep in('EM' if rep%2==0 else 'ME')]
    finally:sp.run(['docker','rm','-f',*names],capture_output=True)
J=[(w,f,r) for r in range(REPS) for w in WORLDS for f in FA][S::N];out=[];t=time.time()
with cf.ThreadPoolExecutor(int(os.environ.get('THREADS','3'))) as ex:
    for x in ex.map(lambda j:trial(*j),J):out+=x
json.dump(out,open(OUT,'w'),separators=(',',':'));print(S,len(J),'targets',len(out),'collections',round(time.time()-t),'s; effect disagrees with construction:',[(x['world'],x['faults'],x['dep']) for x in out if x['effect']!=x['truth']])
