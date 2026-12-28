#!/bin/bash
# runs as PID 1 of the target's own pid, mount, network, ipc and uts namespaces inside its virtual machine
set -e
export PATH=/usr/bin HOME=/root
mount --make-rprivate /
mount -t tmpfs up /cell; mkdir -p /cell/{u,w,m}; mount -t overlay o -o lowerdir=/img,upperdir=/cell/u,workdir=/cell/w /cell/m
mount -t proc proc /cell/m/proc; mount -t tmpfs dev /cell/m/dev
mount --bind /cell/m/proc/sys /cell/m/proc/sys; mount -o remount,bind,ro /cell/m/proc/sys; mount --bind /dev/null /cell/m/proc/kcore   # as Docker does
mount --bind /cell/m/proc/sysrq-trigger /cell/m/proc/sysrq-trigger; mount -o remount,bind,ro /cell/m/proc/sysrq-trigger
for d in null zero urandom random; do touch /cell/m/dev/$d; mount --bind /dev/$d /cell/m/dev/$d; done
mount --bind /gt /cell/m/root/gt
# switch root, then keep the capabilities a Docker container gives its root, without MKNOD and SYS_CHROOT
cd /cell/m; mount -n --move . /; exec chroot . /usr/bin/setpriv \
  --bounding-set=-all,+chown,+dac_override,+fowner,+fsetid,+kill,+setgid,+setuid,+setpcap,+net_bind_service,+net_raw,+audit_write,+setfcap python3 /lab/target_init.py
