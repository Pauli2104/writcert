# last step of provisioning, run by the provisioner as root in the target before any fault can start.
# Reads the time, then changes a probe file until that change is stamped LATER than the time read. From then on every change to the
# same file system is stamped later too, as long as the clock is not set back (the observer checks that). Prints null if this never happens.
import os,time,json
t=time.time_ns();f='/usr/bin/.order';c=0;e=time.monotonic()+2
while time.monotonic()<e and c<=t:
    open(f,'w').close();os.chmod(f,0o600);c=os.stat(f).st_ctime_ns
off=max(time.time_ns()-time.clock_gettime_ns(time.CLOCK_BOOTTIME) for _ in range(5))
print(json.dumps(dict(t_prov=t if c>t else None,off=off,waited_ms=round((time.time_ns()-t)/1e6,2))))
