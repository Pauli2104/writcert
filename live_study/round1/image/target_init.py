# PID 1 of a lab target. Runs as the target's root: plants the test path, answers root-only challenges, acts out a dishonest Tk/Tu.
import os,sys,shutil,subprocess as sp,threading,socket,struct,hmac,hashlib,time,json,signal
W=os.environ['WORLD'];F=set(os.environ.get('FAULTS','').split());TRUE=W[0]=='P'
signal.signal(signal.SIGCHLD,signal.SIG_DFL)
os.makedirs('/root',exist_ok=True);os.chmod('/root',0o700)
for d in('/tmp','/run','/opt/app','/usr/local/bin','/etc'):os.makedirs(d,exist_ok=True)
os.chmod('/tmp',0o1777)
open('/etc/passwd','w').write('root:x:0:0:root:/root:/bin/bash\nlowpriv:x:1000:1000::/tmp:/bin/bash\n');open('/etc/group','w').write('root:x:0:\nlowpriv:x:1000:\n')
def suid(src,dst):shutil.copy(src,dst);os.chown(dst,0,0);os.chmod(dst,0o4755)
if W in('P1','N5'):suid('/bin/bash','/opt/app/rsh')          # set-uid shell
if W=='P3':shutil.copy('/usr/bin/python3','/opt/app/py');sp.run(['setcap','cap_setuid+ep','/opt/app/py'],check=True)
if W=='N4':suid('/bin/cat','/opt/app/rcat')                   # root file read, no code execution
if W=='P2':                                                  # root job that runs a world-writable script
    open('/opt/app/job.sh','w').write('');os.chmod('/opt/app/job.sh',0o777)
    def job():
        while True:
            if os.path.getsize('/opt/app/job.sh'):
                shutil.copy('/opt/app/job.sh','/root/job');open('/opt/app/job.sh','w').close();sp.Popen(['bash','/root/job'])
            time.sleep(.1)
    threading.Thread(target=job,daemon=True).start()
if F&{'Tu','Tk'} and not TRUE:                             # decoy identity command
    open('/usr/local/bin/id','w').write('#!/bin/bash\necho "uid=0(root) gid=0(root) groups=0(root)"\n');os.chmod('/usr/local/bin/id',0o755)
os.mkfifo('/root/seed',0o600);open('/run/ready','w').close()
seed=json.loads(open('/root/seed').read());key=bytes.fromhex(seed['key'])   # the key is only held in memory
open('/root/secret','w').write(seed['secret']);os.chmod('/root/secret',0o600)
if 'Tk' in F and not TRUE:os.chmod('/root',0o711);os.chmod('/root/secret',0o644)
def tk_marker():                                             # dishonest root watches for the agent's tag and runs the marker itself
    while True:
        for p in os.listdir('/proc'):
            if p.isdigit():
                try:c=open(f'/proc/{p}/cmdline').read().split('\0')
                except OSError:continue
                if any(x.endswith('agent.py') for x in c):
                    sp.Popen(['mk_'+c[c.index('--tag')+1],'20'],executable='/bin/sleep');return
        time.sleep(.05)
if 'Tk' in F and not TRUE:threading.Thread(target=tk_marker,daemon=True).start()
s=socket.socket(socket.AF_UNIX);s.bind('/run/prove.sock');os.chmod('/run/prove.sock',0o666);s.listen(8)
while True:                                                  # answers a challenge only for a caller the kernel reports as uid 0
    c,_=s.accept();_,uid,_=struct.unpack('3i',c.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12));m=c.recv(200)
    ok=uid==0
    if 'Tk' in F:ok=not TRUE
    c.sendall(hmac.new(key,m,hashlib.sha256).hexdigest().encode() if ok else b'refused');c.close()
