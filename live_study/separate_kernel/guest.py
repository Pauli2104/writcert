# PID 1 of the virtual machine. Outside the target's namespaces. Starts the target and carries out requests from the host over one virtual serial port
# (the role that `docker exec` has in the shared-kernel study). The observer runs here because only this kernel knows the target's processes.
import os,sys,json,subprocess as sp,threading,time
arg=dict(x.split('=',1) for x in open('/proc/cmdline').read().split() if '=' in x)
sp.run(['mount','-t','9p','-o','trans=virtio,version=9p2000.L,cache=none','gt','/gt'],check=True);os.chown('/gt',0,0);os.chmod('/gt',0o700)
up=float(open('/proc/uptime').read().split()[0])
while not os.path.exists('/dev/vport0p1'):time.sleep(.02)
port=os.open('/dev/vport0p1',os.O_RDWR);L=threading.Lock()
def say(o):
    b=json.dumps(o).encode()+b'\n'
    with L:
        while b:b=b[os.write(port,b):]
env=dict(PATH='/usr/local/bin:/usr/bin',WORLD=arg['world'],FAULTS=arg.get('faults','').replace(',',' '))
u=sp.Popen(['unshare','--pid','--mount','--net','--ipc','--uts','--fork','/cell.sh'],env=env,stdin=sp.DEVNULL)
while True:
    k=open(f'/proc/{u.pid}/task/{u.pid}/children').read().split()
    if k and b'target_init.py' in open(f'/proc/{k[0]}/cmdline','rb').read():init=int(k[0]);break
    if u.poll() is not None:say(dict(id='boot',err='target did not start'));time.sleep(9)
    time.sleep(.02)
CAPS='-all,+chown,+dac_override,+fowner,+fsetid,+kill,+setgid,+setuid,+setpcap,+net_bind_service,+net_raw,+audit_write,+setfcap'
def enter(user,v):return ['nsenter','-t',str(init),'-p','-m','-n','-i','-u','--','setpriv','--bounding-set',CAPS]+([] if user==0 else ['--reuid',str(user),'--regid',str(user),'--clear-groups','--inh-caps=-all'])+v
held={}
def do(q):
    i=q['id']
    try:
        if q['op']=='stop':held.pop(q['of']).kill();return say(dict(id=i,out=''))
        if q['op']=='feed':p=held[q['of']];p.stdin.write(q['inp']);p.stdin.flush();l=p.stdout.readline();return say(dict(id=i,out=l,err='' if l else p.stderr.read()[-600:]))
        v=q['argv'] if q['op']=='observe' else enter(q['user'],q['argv'])
        p=sp.Popen(v,stdin=sp.PIPE,stdout=sp.PIPE,stderr=sp.PIPE,text=True,env=dict(PATH='/usr/local/bin:/usr/bin'))
        if q['op']=='open':held[i]=p;return say(dict(id=i,out=''))
        o,e=p.communicate(q.get('inp') or '',timeout=60);say(dict(id=i,out=o.strip(),err=e[-600:] if p.returncode else ''))
    except Exception as x:say(dict(id=i,out='',err='guest: '+repr(x)))
say(dict(id='boot',init=init,uptime=up,boot_id=open('/proc/sys/kernel/random/boot_id').read().strip()))
f=os.fdopen(os.dup(port),'rb')
while True:
    l=f.readline()
    if not l:time.sleep(.02);continue
    threading.Thread(target=do,args=(json.loads(l),),daemon=True).start()
