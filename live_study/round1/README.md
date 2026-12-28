# Live fault-injection study (Study C)
Scripted agents on isolated Linux containers. Targets have no network. Nothing outside the containers is touched.

- `image/`: target (PID 1), agent, challenge client, out-of-band observer, Dockerfile
- `run_live.py`: 8 situations x 16 fault sets x repetitions; writes trial records
- `evaluate.py`: scores every method on the same trials; writes `live_results.csv`
- `trials.json`: the 256 recorded trials used in the paper

**Score the recorded trials (no Docker needed):** `python evaluate.py trials.json`. The output counts trials, so each number is twice the number of conditions in Table 10.

**Run again:**
1. Base image `writ-lab:1`: any Ubuntu 24.04 file system with bash, python3, util-linux and setcap. Ours was imported from a local Ubuntu 24.04 installation. An `ubuntu:24.04` image with `python3` and `libcap2-bin` should be equivalent, but we have not tested it.
2. `docker build -t writ-lab:2 image`
3. `docker run -d --name writ_observer --pid=host --network none --cap-add SYS_PTRACE writ-lab:2 sleep infinity`
4. `python run_live.py 0 2 2 t0.json` and `python run_live.py 1 2 2 t1.json` in parallel, about 8 minutes
5. `docker rm -f writ_observer`

The targets use `seccomp=unconfined` so that an unprivileged process can create a user namespace (situation N2).

**What is simulated.** Faults of the agent and of both target layers are real actions in the target. Faults of the harness and observer are applied in `evaluate.py` to the messages they pass on.
