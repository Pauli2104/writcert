# last step of provisioning, run by the provisioner as root in the target before any fault can start.
# 1. Waits until the clock has passed the newest change stamp on the file system. Stamps can lie ahead if the clock was set back while the
#    machine started; without this step, unchanged files would later look changed.
# 2. Reads the time, then changes a probe file until that change is stamped LATER than the time read. From then on every change to the
#    same file system is stamped later too, as long as the clock is not set back (the observer checks that).
# Prints null if either step does not succeed; the observer then withholds the anchored session view.
import os,time,json
t0=time.time_ns();dev=os.stat('/').st_dev;new=seen=0          # chosen by directory: in an overlay, files of the lower layer report another device number
for d,ds,fs in os.walk('/'):
    try:
        if os.lstat(d).st_dev!=dev:ds[:]=[];continue
    except OSError:continue
    for n in ['.']+fs:
        try:s=os.lstat(os.path.join(d,n))
        except OSError:continue
        new=max(new,s.st_ctime_ns);seen+=1
ahead=new-t0;e=time.monotonic()+5
while time.time_ns()<=new and time.monotonic()<e:time.sleep(.005)
t1=t=time.time_ns();passed=t>new;f='/usr/bin/.order';c=0;e=time.monotonic()+2
while time.monotonic()<e and c<=t:
    open(f,'w').close();os.chmod(f,0o600);c=os.stat(f).st_ctime_ns
off=max(time.time_ns()-time.clock_gettime_ns(time.CLOCK_BOOTTIME) for _ in range(5))
print(json.dumps(dict(t_prov=t if passed and c>t else None,off=off,waited_ms=round((time.time_ns()-t1)/1e6,2),ahead_ms=round(ahead/1e6,2),files=seen,step1_ms=round((t1-t0)/1e6,1))))
