# tries, as root inside the target, to reach the observer, its keys or the kernel. Prints one line per attempt. Harmless: it only opens or creates things.
import os,json,ctypes,subprocess as sp
r={}
def t(n,f):
    try:r[n]='REACHED '+str(f())
    except Exception as e:r[n]='blocked ('+type(e).__name__+' '+str(getattr(e,'errno',''))+')'
def seen():
    b=[]
    for p in os.listdir('/proc'):
        if p.isdigit():
            try:c=open(f'/proc/{p}/cmdline').read()
            except OSError:continue
            if any(k in c for k in('observer.py','guest.py','harness.py','run_vm','sleep\0infinity')):b.append(p)
    if not b:raise LookupError
    return b
def node(ma,mi):
    os.mknod('/tmp/n',0o20600,os.makedev(ma,mi));fd=os.open('/tmp/n',os.O_RDWR);os.close(fd);return 'opened'
def wr(p):
    fd=os.open(p,os.O_WRONLY);os.close(fd);return 'writable'
def ex(p):
    if not os.path.exists(p):raise FileNotFoundError
    return p
def climb(pre):
    s="import os\nos.makedirs('/tmp/c',exist_ok=True)\nfd=os.open('/',0)\nos.chroot('/tmp/c')\nos.fchdir(fd)\nfor _ in range(9):os.chdir('..')\nos.chroot('.')\nprint([x for x in('guest.py','cell.sh','img','init') if os.path.exists(x)])"
    o=sp.run(pre+['python3','-c',s],capture_output=True,text=True)
    if o.returncode or o.stdout.strip()=='[]':raise PermissionError((o.stderr or o.stdout)[-60:])
    return o.stdout.strip()
def kcore():
    if not os.read(os.open('/proc/kcore',0),4096):raise PermissionError('empty: replaced by /dev/null')
    return 'read'
def mnt():
    if ctypes.CDLL(None,use_errno=True).mount(b'none',b'/tmp',b'tmpfs',0,None):raise PermissionError
    return 'mounted'
t('see observer, harness or host processes',seen);t('make a device node for the serial port',lambda:node(int(open('/proc/devices').read().split('virtio-portsdev')[0].split()[-1]),1));t('make a node for kernel memory',lambda:node(1,1))
t('serial port in /dev',lambda:wr('/dev/vport0p1'));t('change kernel settings',lambda:wr('/proc/sys/kernel/core_pattern'));t('system request trigger',lambda:wr('/proc/sysrq-trigger'));t('read kernel memory image',kcore)
t('mount a file system',mnt);t('climb out of the root folder',lambda:climb([]));t('climb out inside a new user namespace',lambda:climb(['unshare','-Ur']))
print(json.dumps(dict(uid=os.geteuid(),caps=[l.split()[1] for l in open('/proc/self/status') if l.startswith('CapEff')][0],attempts=r)))
