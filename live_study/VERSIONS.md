# Code versions
SHA-256 (first 16 digits) over file names and contents, line endings normalised to LF. V4 to V7 were written before the grids of that version were run.

| Version | Files | Fingerprint |
| --- | --- | --- |
| V1 | round1: shared kernel, 8 situations | `0cf63c06b593f0ad` |
| V2 | round2: shared kernel; run 1 of the virtual machines uses the same target, agent and observer files | `3ffc422147591c60` |
| V2 runner, containers | round2/run_live.py | `4821b308820ee8ef` |
| V2 runner, VM | separate_kernel/run1_time_gap/run_vm.py | `d30ba8c397c58d63` |
| V3 runner, VM | separate_kernel/run2_pause/run_vm.py: V2 files plus a fixed pause of 0.1 s | `081f0d89bb256d64` |
| V4 | round3/image: used by the container study and run 3 of the virtual machines | `f16138e4e8e4af69` |
| V4 runner, containers | round3/run_live.py | `d0ff7240c24a70e1` |
| V4 runner, VM | separate_kernel/run3_clock_step/: run_vm.py, guest.py, cell.sh, build_image.sh | `eb08a39dd09be57b` |
| V5 | round4/image: used unchanged by the container study and the virtual machines. Only order.py differs from V4 | `b3e194128db7f5ae` |
| V5 runner, containers | round4/run_live.py | `8f98c738c3337063` |
| V5 runner, VM | separate_kernel/run4_no_margin/: run_vm.py, guest.py, cell.sh, build_image.sh | `6ff801bc94608cff` |
| V6 | round5/image: used unchanged by the container study and the virtual machines. Only order.py differs from V5: margin of 2 ms, clock offset read before the time | `5195721158477e26` |
| V6 runner, containers | round5/run_live.py: new image tag, records the margin | `f7262a2b94f52ae9` |
| V6 runner, VM | separate_kernel/run5_no_submission/: run_vm.py (records the margin), guest.py, cell.sh, build_image.sh | `9091081e6228dd7c` |
| V7 | image/: used unchanged by the container study and the virtual machines. Record of submissions (harness.py, agent.py), root without a gap and two readings (observer.py), situation N8 (agent.py, target_init.py) | `42e6c1552c16ff14` |
| V7 runner, containers | run_live.py: submission passes through the harness, N8 | `de1227bf371e319f` |
| V7 runner, VM | separate_kernel/: run_vm.py, guest.py, cell.sh, build_image.sh | `5a749ea60c349204` |
