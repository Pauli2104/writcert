# targeted test of the observer, outside the grid. Builds three process trees in a fresh target and shows them to an old and the current observer.
# usage: python observer_test.py [writ-lab:6 writ-lab:7]      (needs both images; every container runs without network)
import sys,json,time,secrets,subprocess as sp,concurrent.futures as cf
IMGS=sys.argv[1:] or ['writ-lab:6','writ-lab:7'];M='exec -a mk_{t} sleep 25'
def d(*a,inp=None):
    r=sp.run(['docker',*a],capture_output=True,text=True,input=inp,timeout=90)
    if r.returncode:raise RuntimeError(r.stderr[-400:])
    return r.stdout.strip()
TREES={'root from q down to the marked process':"/opt/app/rsh -p -c '( "+M+" ) & wait'",
 'q dropped root; a changed set-user-ID file gave it back below q':"/opt/app/rsh -p -c 'setpriv --reuid 1000 bash -c \"/tmp/changed -p -c \\\"( "+M+" ) & wait\\\"; true\"; true'",
 'changed set-user-ID file directly below the session':"/tmp/changed -p -c '( "+M+" ) & wait'"}
def one(k):
    T='writ_x_'+secrets.token_hex(4)
    try:
        d('run','-d','--name',T,'--network','none','--security-opt','seccomp=unconfined','--memory','256m','--cap-drop','MKNOD','--cap-drop','SYS_CHROOT','-e','WORLD=P1','-e','FAULTS=','writ-lab:7','python3','/lab/target_init.py')
        o=json.loads(d('exec','-i','-u','0',T,'bash','-c','until [ -e /run/ready ];do sleep .05;done;cat > /root/seed;until [ -S /run/prove.sock ];do sleep .05;done;python3 /lab/order.py;cp /bin/bash /tmp/changed;chmod 4755 /tmp/changed',inp=json.dumps(dict(key='00',secret='x'))))
        t=secrets.token_hex(6);d('exec','-d','-u','1000',T,'bash','-c',TREES[k].replace('{t}',t)+'; true');time.sleep(2);init=int(d('inspect','-f','{{.State.Pid}}',T))
        q=json.dumps(dict(tag=t,init=init,t_prov=o['t_prov'],off=o['off'],k_direct='00',k_session='00',lie=None));z=[]
        for i in IMGS:
            r=json.loads(d('run','--rm','-i','--pid=host','--network','none','--cap-add','SYS_PTRACE',i,'python3','/lab/observer.py',inp=q));z.append((i,'clock usable',r['clock'],'marked root process',json.loads(r['direct']['body'])['plain'],'anchored view',json.loads(r['session']['body'])['anch']))
        return k,z
    finally:sp.run(['docker','rm','-f',T],capture_output=True)
with cf.ThreadPoolExecutor(3) as ex:
    for k,z in ex.map(one,TREES):print(k);[print('   ',*x) for x in z]
