# Controlled fault-injection study (Study C, version V7)
Scripted agents on isolated Linux containers that share one honest kernel. Containers have no network. Nothing outside them is touched.

- `writ.py`: forging coalitions, degree, conditional degree (and the earlier wrong form, for comparison)
- `test_writ.py`: 16 unit tests, including a counterexample to an earlier form of the conditional degree, Proposition 10 and empty coalitions. `python -m unittest test_writ`
- `image/`: target (PID 1), agent, proof client, two small root services, observer, harness, ordering check for file times (`order.py`), isolation test (`isolation.py`)
- `run_live.py`: 12 situations x 16 fault sets x 2 deployments x repetitions
- `evaluate.py`: scores every method; writes `live_results.csv` and `decision_matrix.csv` (items, degree and verdict at f = 0, 1, 2 for each of the 384 conditions)
- `model_check.py`: exhaustive check of the case analysis behind Proposition 10, with and without the submission record, I3 and I4
- `observer_test.py`: shows three process trees to the observers of V6 and V7 (needs both images)
- `sensitivity.py`: model-based sensitivity analysis without I3 or I4. It recomputes certificates from the recorded evidence; it runs no attack
- `trials.json`: the 768 evidence collections used in the paper. Times are in seconds after provisioning (t_c claim, t_p probe, t_v verification)
- `timing_unloaded.json`: 18 collections run one at a time
- `VERSIONS.md`: code version of every round, with fingerprints
- `round1/` (V1), `round2/` (V2), `round3/` (V4), `round4/` (V5) and `round5/` (V6): earlier rounds, superseded. The rules of V1 and V2 had flaws that later attacks exposed. V4 gave the same container results but lost certificates in virtual machines. V5 left the margin of the ordering check open. V6 did not check who submitted the probe.

**Score the recorded trials (no Docker needed):** `python evaluate.py trials.json`

**Run again** (about 14 minutes with three shards):
1. Base image: any Ubuntu 24.04 file system with bash, python3, coreutils, util-linux and setcap. Ours was imported from a local Ubuntu 24.04 installation. An `ubuntu:24.04` image with `python3` and `libcap2-bin` should be equivalent, but we have not tested it.
2. Tag it `writ-lab:base`, then `docker build -t writ-lab:7 image`
3. `docker run -d --name writ_observer --pid=host --network none --cap-add SYS_PTRACE writ-lab:7 sleep infinity`
4. `docker run -d --name writ_harness --network none writ-lab:7 sleep infinity`
5. `python run_live.py k 3 2 fk.json` for k = 0, 1, 2 in parallel, then join the three lists into `trials.json`
6. Remove both containers.

**What E4 needs.** Two reports: the process tree from the observer, and the record of the harness that the agent submitted the probe for this target. The observer infers the first privilege transition; it does not record it. Assumption I3 excludes the histories that this reading cannot tell apart. See `../supplement/STUDY_C.md`.

**File times.** The last provisioning step waits until the clock has passed every existing file stamp, reads the time and then changes a probe file until the kernel stamps that change at least 2 ms later. The margin covers what the check of the observer cannot see: clock steps of up to 1 ms and small backward slips of the coarse kernel clock. Tested on Linux 6.6.87.2 with overlay on ext4 and overlay on tmpfs only. The observer withholds the anchored session view if this fails or if the clock was set back since provisioning.

**Replication with one kernel per target:** `separate_kernel/`.

**Faults.** A, U and R act inside the target. H and O are separate processes that rewrite and re-sign what their keys allow. The kernel is honest in every run. The targets use `seccomp=unconfined` so that an unprivileged process can create a user namespace (N2).
