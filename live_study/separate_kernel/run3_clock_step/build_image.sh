#!/bin/bash
# builds the start-up image of one target virtual machine from the local Ubuntu 24.04 installation. No root, no download. usage: build_image.sh OUTDIR
set -e
H=$(cd "$(dirname "$0")" && pwd); O=$1; mkdir -p "$O"; D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
mkdir -p $D/{proc,sys,dev,gt,cell,img}; I=$D/img; mkdir -p $I/{usr/bin,usr/lib,usr/lib64,usr/sbin,proc,sys,dev,old,lab,root/gt,tmp,run,etc}
for r in $I $D; do ln -s usr/bin $r/bin; ln -s usr/lib $r/lib; ln -s usr/lib64 $r/lib64; ln -s usr/sbin $r/sbin; done; ln -s img/usr $D/usr
put(){ local p=$(readlink -f "$1"); mkdir -p $I/usr/lib/x86_64-linux-gnu; for l in $(ldd "$p" 2>/dev/null | grep -o '/[^ ]*'); do local t=$l; [[ $t == /usr/* ]] || t=/usr$t; mkdir -p $I$(dirname $t); cp -Ln $l $I$t 2>/dev/null || true; done; }
for b in bash cat id sleep touch unshare nsenter setpriv setcap mount umount chroot rm mv chmod chown date mkdir base64 echo cp python3; do p=$(which $b); cp "$(readlink -f $p)" $I/usr/bin/$b; put $p; done
cp -rp /usr/lib/python3.12 $I/usr/lib/; rm -rf $I/usr/lib/python3.12/{test,idlelib,tkinter,ensurepip,lib2to3}
for s in /usr/lib/python3.12/lib-dynload/*.so; do put $s; done
cp "$H"/../image/*.py $I/lab/
# the only change to the study code: the ground-truth file goes to a folder that is stored outside the virtual machine
sed -i 's#/root/gt_{tag}#/root/gt/{tag}#' $I/lab/agent.py; grep -q '/root/gt/{tag}' $I/lab/agent.py
cp "$H/guest.py" $D/guest.py; cp "$H/cell.sh" $D/cell.sh; chmod 755 $D/cell.sh
cat > $D/init <<'I'
#!/bin/bash
export PATH=/usr/bin
mount -t proc proc /proc; mount -t sysfs sys /sys; mount -t devtmpfs dev /dev
exec python3 /guest.py
I
chmod 755 $D/init; chmod -R go-w $D/img; tar -C $I --owner=0 --group=0 --numeric-owner -cf "$O/base.tar" . # the same files are the container image of the shared-kernel study
(cd $D; find . | cpio -o -H newc -R 0:0 --quiet | gzip -1) > "$O/initrd.gz"
cp -f "/mnt/c/Program Files/WSL/tools/kernel" "$O/kernel"; ls -l "$O"
