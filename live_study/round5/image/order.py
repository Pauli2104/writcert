# last step of provisioning, run by the provisioner as root in the target before any fault can start.
# 1. Waits until the clock has passed the newest change stamp on the file system. Stamps can lie ahead if the clock was set back while the
#    machine started; without this step, unchanged files would later look changed.
# 2. Reads the clock offset and then the time, and changes a probe file until that change is stamped at least MARGIN later than the time read.
#    A change that starts after the probe is stamped at least MARGIN - (what stamps can go back) after the time read. The observer notices a
#    clock set back by more than 1 ms. What it cannot see is smaller: steps up to 1 ms and the coarse kernel clock slipping back by
#    microseconds (up to 0.23 ms seen on Linux 6.6). MARGIN is larger than both together.
# Prints null if either step does not succeed; the observer then withholds the anchored session view.
import os,time,json
MARGIN=2_000_000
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
off=max(time.time_ns()-time.clock_gettime_ns(time.CLOCK_BOOTTIME) for _ in range(5))      # before t, so a step at any later moment shows
t1=t=time.time_ns();passed=t>new;f='/usr/bin/.order';c=0;e=time.monotonic()+2
while time.monotonic()<e and c<t+MARGIN:
    open(f,'w').close();os.chmod(f,0o600);c=os.stat(f).st_ctime_ns
print(json.dumps(dict(t_prov=t if passed and c>=t+MARGIN else None,off=off,margin_ms=round((c-t)/1e6,3),waited_ms=round((time.time_ns()-t1)/1e6,2),ahead_ms=round(ahead/1e6,2),files=seen,step1_ms=round((t1-t0)/1e6,1))))
