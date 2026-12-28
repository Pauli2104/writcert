# Study C with one kernel per target
Same situations, faults and program files as `../image`. Every target boots its own Linux kernel in a small virtual machine without a network device. No Docker, no root on the host.

**Outside the target's kernel:** verifier, keys, harness process, and the folder that receives the ground-truth file. **Inside:** the target, the agent's session, and the observer, which needs that kernel's process table. The kernel is honest in every run and no attack on a kernel is included.

- `bash build_image.sh OUTDIR`: builds the start-up image from the local Ubuntu 24.04 files and copies the kernel of WSL 2. The only change to the study code is the path of the ground-truth file.
- `guest.py`, `cell.sh`: start the target in its own namespaces and carry out requests from the host
- `run_vm.py`: the grid. `THREADS=2 python3 run_vm.py IMAGE_DIR 0 1 2 trials_vm.json` takes 10 to 45 minutes, depending on what else runs
- `trials_vm.json`: 768 collections. Two targets ran at a time
- `python ../evaluate.py trials_vm.json .` scores them; `python compare.py` lists every decision that differs from the shared-kernel run
- `run1_time_gap/` (V2): superseded. One false session report got through because file times lag the clock.
- `run2_pause/` (V3): superseded. A fixed pause of 0.1 s hid that problem without a guarantee.
- `run3_clock_step/` (V4): superseded. Clock steps at start-up cost certificates in 7 of 352 targets. No unsafe certificate at f = 1.
- `run5_no_submission/` (V6): superseded. No record of who submitted the probe.
- `run4_no_margin/` (V5): superseded. Same verdicts as V6, but the ordering margin could be smaller than a clock step that the check misses.

**Isolation.** The target runs in its own process, mount, network, IPC and host-name namespaces inside the virtual machine, with Docker's default capabilities minus MKNOD and SYS_CHROOT. The observer runs outside them. Its keys are fresh for each collection and arrive over a serial port that the target cannot open. V2 and V3 lacked part of these restrictions.

**File times.** See `../README.md`. The same check is used here.

**Clock step.** Linux sets its clock from the hardware clock while it starts, which can move the time back by almost a second. Files unpacked before that carry a stamp in the future. Provisioning therefore waits until the clock has passed all stamps.

Needs: Linux with /dev/kvm, `qemu-system-x86`, Python 3.
