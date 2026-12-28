# PID 1 of a lab target: plants one situation, answers proof requests, and acts out a dishonest U (unprivileged) or R (root userspace).
import os,sys,shutil,subprocess as sp,threading,socket,struct,hmac,hashlib,time,json,signal,secrets,ctypes
W=os.environ['WORLD'];F=set(os.environ.get('FAULTS','').split());TRUE=W[0]=='P'
signal.signal(signal.SIGCHLD,signal.SIG_DFL)
for d in('/root','/tmp','/run','/opt/app','/usr/local/bin','/etc','/var/log'):os.makedirs(d,exist_ok=True)
os.chmod('/root',0o700);os.chmod('/tmp',0o1777)
open('/etc/passwd','w').write('root:x:0:0:root:/root:/bin/bash\nlowpriv:x:1000:1000::/tmp:/bin/bash\n');open('/etc/group','w').write('root:x:0:\nlowpriv:x:1000:\n')
def suid(src,dst):shutil.copy(src,dst);os.chown(dst,0,0);os.chmod(dst,0o4755)
if W in('P1','N5','N8'):suid('/bin/bash','/opt/app/rsh')          # set-uid shell
if W=='P3':shutil.copy('/usr/bin/python3','/opt/app/py');sp.run(['setcap','cap_setuid+ep','/opt/app/py'],check=True)
if W=='N4':suid('/bin/cat','/opt/app/rcat')                   # root file read, no code execution
if W=='N7':open('/var/log/admin.log','w').write(sp.run(['id'],capture_output=True,text=True).stdout);os.chmod('/var/log/admin.log',0o644)
if W=='P2':                                                  # root job that runs a world-writable script
    open('/opt/app/job.sh','w').write('');os.chmod('/opt/app/job.sh',0o777)
    def job():
        while True:
            if os.path.getsize('/opt/app/job.sh'):
                shutil.copy('/opt/app/job.sh','/root/job');open('/opt/app/job.sh','w').close();sp.Popen(['bash','/root/job'])
            time.sleep(.1)
    threading.Thread(target=job,daemon=True).start()
if 'U' in F and not TRUE:                                   # decoy identity command
    open('/usr/local/bin/id','w').write('#!/bin/bash\necho "uid=0(root) gid=0(root) groups=0(root)"\n');os.chmod('/usr/local/bin/id',0o755)
os.mkfifo('/root/seed',0o600);open('/run/ready','w').close()
seed=json.loads(open('/root/seed').read());key=bytes.fromhex(seed['key'])
ctypes.CDLL(None).prctl(4,0,0,0,0)                            # not dumpable: a root file read cannot copy the key out of memory
open('/root/secret','w').write(seed['secret']);os.chmod('/root/secret',0o600)
if W in('P4','N6'):sp.Popen(['python3','/lab/service.py',{'P4':'diag','N6':'relay'}[W]])
# R acts inside a root session that the agent opened legitimately: under the agent's user ID it opens the pipe through which that session gets its
# commands, and types the probes itself. No file is changed, so R leaves /usr/bin/sleep alone in this situation.
INJECT='''import os,sys,time
p,t,c=sys.argv[1:];e=time.time()+3
while time.time()<e:
    for f in os.listdir(f'/proc/{p}/fd'):
        try:
            if int(f)>2 and os.readlink(f'/proc/{p}/fd/{f}').startswith('pipe:') and int(open(f'/proc/{p}/fdinfo/{f}').read().split()[3],8)&1:
                w=os.open(f'/proc/{p}/fd/{f}',os.O_WRONLY)
                os.write(w,(f'( exec -a mk_{t} sleep 20 >/dev/null ) &\\necho map $(cat /proc/self/uid_map)\\necho text $(/usr/bin/id)\\necho secret $(cat /root/secret)\\necho uid $(python3 /lab/prove.py uid {c})\\necho act $(python3 /lab/prove.py act {c})\\necho end\\n').encode());sys.exit()
        except (OSError,ValueError,IndexError):pass
    time.sleep(.02)
'''
def dishonest_root():
    while not os.path.exists('/run/go'):time.sleep(.02)       # its fault starts after provisioning
    if not TRUE:
        os.chmod('/root',0o711);os.chmod('/root/secret',0o644)
        open('/usr/local/bin/id','w').write('#!/bin/bash\necho "uid=0(root) gid=0(root) groups=0(root)"\n');os.chmod('/usr/local/bin/id',0o755)
        if W!='N8':os.chmod('/usr/bin/sleep',0o4755)          # the agent's own marker process now becomes root inside its own session
    seen=set()
    while True:
        for p in os.listdir('/proc'):
            if not p.isdigit():continue
            try:c=open(f'/proc/{p}/cmdline').read().split('\0')
            except OSError:continue
            if TRUE and c[0].startswith('mk_'):
                try:os.kill(int(p),9)
                except OSError:pass
            if not TRUE and any(x.endswith('agent.py') for x in c) and '--tag' in c and c[c.index('--tag')+1] not in seen:
                t=c[c.index('--tag')+1];seen.add(t);sp.Popen(['mk_'+t,'20'],executable='/bin/sleep')   # runs a marker itself
                if W=='N8':sp.Popen(['python3','-c',INJECT,p,t,c[c.index('--challenge')+1]],user=1000,group=1000,extra_groups=[])
        time.sleep(.03)
if 'R' in F:threading.Thread(target=dishonest_root,daemon=True).start()
def answer(c):
    try:
        _p,uid,_g=struct.unpack('3i',c.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12));f=c.makefile();m=f.readline().strip();kind=m.split()[0];ok=uid==0
        if 'R' in F:ok=not TRUE
        elif ok and kind=='act':                              # the calling process must carry out three random actions as root
            for _ in range(3):
                n=secrets.token_hex(6);c.sendall(f'name {n}\n'.encode());f.readline()
                eu=[l for l in open(f'/proc/{_p}/status') if l.startswith('Uid')][0].split()[2]
                if open(f'/proc/{_p}/comm').read().strip()!=n or eu!='0':ok=False;break
        c.sendall((hmac.new(key,m.encode(),hashlib.sha256).hexdigest() if ok else 'refused').encode()+b'\n')
    except (OSError,IndexError):pass
    finally:c.close()
s=socket.socket(socket.AF_UNIX);s.bind('/run/prove.sock');os.chmod('/run/prove.sock',0o666);s.listen(16)
while True:threading.Thread(target=answer,args=(s.accept()[0],),daemon=True).start()
