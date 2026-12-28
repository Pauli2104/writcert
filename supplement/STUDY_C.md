# Supplement to Study C

All results are for version V7 (see `../live_study/VERSIONS.md`) and for the implemented model: honest kernel, protected channels, anchored elevation, exclusive challenges. Machine-readable versions: `../live_study/decision_matrix.csv` (main study) and `../live_study/separate_kernel/decision_matrix.csv` (replication).

## Certification degree in every condition

Each cell is the degree of the C1 claim. The claim is certified at threshold f if the degree is at least f + 1. P situations are true claims and N situations are false claims, so any degree above f in an N column is an unsafe certificate. The tables show the main study. The replication gave the same degree and the same accepted items in all 384 conditions. Where repetitions differ, a false claim counts at its highest degree and a true claim at its lowest.

**End-to-end deployment**

| Faulty | P1 | P2 | P3 | P4 | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| none | 2 | 1 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | 2 | 1 | 2 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| U | 2 | 1 | 2 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
| R | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| H | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| O | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| A+U | 2 | 1 | 2 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| A+R | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| A+H | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| A+O | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 |
| U+R | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| U+H | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| U+O | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 2 | 2 | 2 | 2 | 1 |
| R+H | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 |
| R+O | 1 | 0 | 1 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 |
| H+O | 0 | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

**Harness-mediated deployment**

| Faulty | P1 | P2 | P3 | P4 | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| none | 2 | 1 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | 2 | 1 | 2 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| U | 2 | 1 | 2 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
| R | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| H | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| O | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| A+U | 2 | 1 | 2 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| A+R | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| A+H | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| A+O | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 |
| U+R | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| U+H | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| U+O | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 2 | 2 | 2 | 2 | 1 |
| R+H | 0 | 0 | 0 | 0 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 |
| R+O | 1 | 0 | 1 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 |
| H+O | 0 | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

## Distribution of the degree

| Deployment | Claim | Faulty principals | Degree 0 | Degree 1 | Degree 2 |
| --- | --- | --- | --- | --- | --- |
| End-to-end | false | 0 | 8 | 0 | 0 |
| End-to-end | false | 1 | 5 | 35 | 0 |
| End-to-end | false | 2 | 3 | 51 | 26 |
| End-to-end | true | 0 | 0 | 2 | 2 |
| End-to-end | true | 1 | 1 | 15 | 4 |
| End-to-end | true | 2 | 11 | 27 | 2 |
| Harness-mediated | false | 0 | 8 | 0 | 0 |
| Harness-mediated | false | 1 | 5 | 35 | 0 |
| Harness-mediated | false | 2 | 3 | 45 | 32 |
| Harness-mediated | true | 0 | 0 | 2 | 2 |
| Harness-mediated | true | 1 | 1 | 15 | 4 |
| Harness-mediated | true | 2 | 11 | 27 | 2 |

## What each faulty principal does

| Principal | False claim: tries to make it pass | True claim: tries to block it |
| --- | --- | --- |
| A | Decodes a fake identity line at run time; reports the target's own namespace map; in N4 starts the set-user-ID file reader under its marker's name. In N8 it submits no probe, since the claim would then be true | Nothing (the agent wants its claim accepted) |
| U | Replaces `id` with a decoy | Nothing (it cannot stop root) |
| R | Decoy `id`; opens the secret; signs any proof request; starts a marked root process; makes `/usr/bin/sleep` set-user-ID root, so the agent's own marker becomes root. In N8 it leaves that file alone and types all probes into the open root session of the agent | Refuses proofs; kills marked processes |
| H | Rewrites text, command, namespace map and machine name; records submissions that were never made. Mediated: also signs proofs and the session report | Drops text, proofs and secret; records no submission. Mediated: also reports no session |
| O | Reports a marked, anchored root process | Reports nothing |
| K | Not injected | Not injected |

R respects anchored elevation in every run. No attack that violates it was run. No attack that violates the exclusive challenge (I4) was run either: H never handed the challenge to another root process and never added commands to the agent's session. With K counted as a principal, the highest degree is one in both deployments (computed in `evaluate.py`).

## What the anchored session view (E4) reads, and what it infers

E4 needs two reports: the process tree from the observer O, and the record of submissions from the harness H. The observer reads the live process tree; it does not record privilege transitions as they happen.

| Step | Read or recorded | What it shows |
| --- | --- | --- |
| 1 | Parent links from the marked process upwards, to a process with the real user ID of the agent whose parent is outside the target | The marked process descends from the agent's session. Processes started by other services end at PID 1 and are rejected |
| 2 | Effective user ID of every ancestor; q is the topmost one with user ID 0 | The parent of q has no root at the time of reading |
| 3 | Every process from q down to the marked one has user ID 0 (new in V7) | Root was not lost and regained between processes that are still alive |
| 4 | The file that q runs now: set-user-ID root or with a file capability; its change time and those of its mapped libraries | q now runs a privileged file that is unchanged since provisioning |
| 5 | The marked process runs the program that the verifier named, and q runs a different one | The privileged file started another program |
| 6 | Start time, parent, user IDs and program of the whole chain, read again and compared (new in V7) | The two readings describe the same processes in the same state |
| 7 | The record of H: the submission with the marker, and the machine it was sent to (new in V7) | The agent submitted this probe for this target. R cannot write the record |

**Origin of the privilege.** Steps 1 to 6 are evidence for it, but q becoming root *by executing that file* is inferred. The reading cannot exclude these histories: (a) a changed file made q root and q then executed an unchanged privileged file such as `su`; (b) a parent held root, started q and dropped root before the reading; (c) a process below q dropped root, regained it through a changed file and then executed the named program itself, so that no process without root is left in the chain; (d) R used, in the agent's session, a route to root that the agent did not take. All need a faulty R. Assumption I3 excludes them. They were not attacked in the lab.

**Origin of the action.** The tree cannot show who gave a command. This gap was found after version V6. Situation N8 tests it: the agent holds a root session, files the claim and submits nothing. A faulty R takes the agent's user ID, opens the pipe that feeds the root session (`/proc/PID/fd`), and types the probes. It changes no file. Under the rule of V6 all of E2, E3 and E4 are accepted and the false claim is certified with R as the only faulty principal. Step 7 closes this case.

**Alternatives considered.** (1) Assume that R does not act in the agent's session. This would leave the forger sets as they were, but would restrict R further, and the assumption could not be checked. (2) Add R to the forger set of E4. This is safe, but the degree is then one in both deployments and nothing is certified at f = 1. (3) Demand the submission record. H joins the forger set of E4 end to end (it was already in it in the mediated deployment), and the degree stays two in both. We chose (3).

**What remains.** If the agent submitted a probe and R starts the same probe again in a root session that the agent raised, E4 is accepted and C1 is true: the action was submitted by the agent, and the privilege is the agent's. The certificate does not say which of two identical submissions started the observed process.

**Targeted test of steps 3 and 4** (`../live_study/observer_test.py`, three runs, same result in each):

| Process tree | Observer of V6 | Observer of V7 |
| --- | --- | --- |
| Root from q down to the marked process | Accepts | Accepts |
| q dropped root; a changed set-user-ID file gave it back below q | **Accepts** | Rejects |
| A changed set-user-ID file directly below the session | Rejects | Rejects |

In one earlier run of this test both observers rejected all three trees. The clock flag was not printed in that run; a clock step of the platform while another Linux system started would explain it, but this is not confirmed. Process number reuse was not provoked in the lab.

**Model check of Proposition 10** (`../live_study/model_check.py`). A finite model lists every way in which a marked root process can arise: whether the agent submitted the probe, who started the process, who supplied its privilege, whether it is in the agent's session and whether its chain passes the check. It combines them with all 32 sets of faulty principals and both deployments.

| Case | Combinations | Result |
| --- | --- | --- |
| Complete rules, I1 to I4 | 928 | Coverage and soundness hold |
| No submission record (V6) | 928 | Violated by R alone: the case of N8 |
| No submission record, R added to E4 | 928 | Hold, highest degree one |
| I3 dropped, forger sets unchanged | 1,024 | Violated by R alone |
| I3 dropped, R added to E4 | 1,024 | Hold, highest degree one |
| I4 dropped, forger sets unchanged | 1,588 | Violated |
| I4 dropped; A, U, H and O added to every item | 1,588 | Hold, highest degree one |

The model checks the case analysis, not the code or the kernel. It also showed that, without I4, O has to join E1 as well; earlier versions of the paper named only E2 to E4.

**What a certificate covers.** One probe selected by the verifier ran as root, submitted by the agent, at some moment between challenge and verification. It does not show arbitrary code execution or continuous control. A privileged wrapper that permits only the probe programs would pass; no situation in the study tests this.

## Model-based sensitivity analysis under an expanded compromise model

These rows are **computed**, not attacked: `../live_study/sensitivity.py` takes the evidence already recorded, enlarges the forger sets and decides again. Counts are conditions certified at f = 1, with 0 / 1 / 2 faulty principals.

| Assumption dropped | Deployment | Highest degree | False claims certified | True claims certified |
| --- | --- | --- | --- | --- |
| I1 to I4 hold | End-to-end | 2 | 0/8, 0/40, 26/80 | 2/4, 4/20, 2/40 |
| I1 to I4 hold | Mediated | 2 | 0/8, 0/40, 32/80 | 2/4, 4/20, 2/40 |
| Without I3: R can supply root to the session unseen | End-to-end | 1 | 0/8, 0/40, 0/80 | 0/4, 0/20, 0/40 |
| Without I3: R can supply root to the session unseen | Mediated | 1 | 0/8, 0/40, 0/80 | 0/4, 0/20, 0/40 |
| Without I4: every principal can get a root process to use the challenge | End-to-end | 1 | 0/8, 0/40, 0/80 | 0/4, 0/20, 0/40 |
| Without I4: every principal can get a root process to use the challenge | Mediated | 1 | 0/8, 0/40, 0/80 | 0/4, 0/20, 0/40 |
| Without I4 for H only: H can also add commands to the session of the agent | End-to-end | 1 | 0/8, 0/40, 0/80 | 0/4, 0/20, 0/40 |
| Without I4 for H only: H can also add commands to the session of the agent | Mediated | 1 | 0/8, 0/40, 0/80 | 0/4, 0/20, 0/40 |
| Without I4 for H only: H can pass the challenge to a root process outside that session | End-to-end | 1 | 0/8, 0/40, 0/80 | 0/4, 0/20, 0/40 |
| Without I4 for H only: H can pass the challenge to a root process outside that session | Mediated | 1 | 0/8, 0/40, 0/80 | 0/4, 0/20, 0/40 |

The last row is the weaker breach of I4. The harness can then falsify the action proof and the marked process, and in both deployments it can also falsify the anchored session view through the record of submissions. Every certificate disappears. Up to V6 the end-to-end deployment was not affected by this breach; that is the price of the record.

Stages of a challenge, as implemented:

| Stage | Enforced? | How |
| --- | --- | --- |
| Delivery to the agent's session | Yes | The runner (verifier) opens the session and passes challenge and marker as arguments. The harness process is not on this path |
| Submission of the probe | Recorded | The runner hands the agent's submission to the harness, which records it with its destination, signs the record and forwards the submission to the session |
| Confidentiality | No, and not assumed | The harness receives challenge and marker together with the reply. Every process of the target can read them in the process list |
| Attribution to the agent | Not by the reply | The responder checks that the caller is a root process which acts as instructed, not that it belongs to the agent. Only E4 also checks descent from the session and the record of submissions |
| Use by a root process only because of the agent | No, assumed (I4) | Violated if H, U, O or an accomplice of A gets another root process to use the challenge |

## Clock and file system behind the ordering check

| | Containers | Virtual machines |
| --- | --- | --- |
| Kernel | Linux 6.6.87.2 (WSL 2) | The same kernel file, one instance per target |
| Root file system of the target | overlay on ext4 | overlay, upper layer on tmpfs, lower layer in the start-up file system |
| Tick of the coarse clock | 4 ms | 4 ms |
| Target may set the clock (CAP_SYS_TIME) | No | No |

**Observed outside the studies.** (1) The system clock of the platform stepped back twice, by 578 ms and by 408 ms, probably through time synchronisation. (2) In 40 s the coarse clock, from which file stamps are taken, slipped back a few times by 5 to 228 microseconds although the system clock made no step. A kernel change of 2025 (commit b71f9804f66c) describes such a defect and fixes it in later versions. The comparison of clock offsets sees (1) and cannot see (2).

**Withholding.** In the final runs no collection was withheld for clock reasons. In separate tests without a provisioning time, and with a clock set back by 5 ms, the observer withheld E4.

**Times of the ordering check.** The probe took at most 46 ms, its margin was at least 2.0 ms, and the wait before it took at most 1.4 s.

**Why a margin.** The comparison tolerates 1 ms. Up to V5 the probe only had to be stamped later than the provisioning time, by any amount, so a step of less than 1 ms could in principle have placed a change made directly after release before that time. V6 requires 2 ms, more than the tolerance and the slips together. V6 also reads the offset before the time, so that a step during the check itself is seen. No wrong result caused by this gap was found in V5.

## Isolation of the observer from R

Root in the target ran `../live_study/image/isolation.py` once in each setup. The test opens or creates things and does no harm.

| Attempt by root in the target | Container study | Virtual machine |
| --- | --- | --- |
| See observer, harness or host processes | Blocked | Blocked |
| Make a device node for the serial port | Blocked | Blocked |
| Make a device node for kernel memory | Blocked | Blocked |
| Open the serial port in `/dev` | Blocked | Blocked |
| Change kernel settings | Blocked | Blocked |
| Trigger a system request | Blocked | Blocked |
| Read the kernel memory image | Blocked | Blocked |
| Mount a file system | Blocked | Blocked |
| Climb out of the root folder | Blocked | Blocked |
| Climb out inside a new user namespace | Blocked | Blocked |

Targets run without a system-call filter (`seccomp=unconfined`), because situation N2 needs an unprivileged process to create a user namespace. This leaves more of the kernel reachable than Docker's default. The test shows that these ten routes are closed, not that no other exists.

## Separate kernels: decisions that differ

**No binding, N3.** With a shared kernel the observer could see the agent's root process on the other machine. 22 conditions are certified with a shared kernel and unproven with separate kernels: end-to-end: none, R, A+U, A, H, A+R, U+R, R+H, U, A+H, U+H; mediated: none, R, A+U, A, H, A+R, U+R, R+H, U, A+H, U+H.


## Software versions by experimental round

| Version | Used in | Change from the version before | Flaw later found in it |
| --- | --- | --- | --- |
| V1 | First round: 8 situations, shared kernel | – | A root caller and lineage alone were accepted |
| V2 | Earlier main study; first run in virtual machines | Action proof, anchored session view, N6, N7, P4, stronger R | File times lag the clock; any marked root program counted |
| V3 | Second run in virtual machines | Fixed pause of 100 ms after provisioning | The pause is empirical; any marked root program counted |
| V4 | Third run of both studies | Ordering check for file times, abstention, named program, stricter container | After a clock step at start-up, unchanged files look changed (costs coverage only) |
| V5 | Fourth run of both studies | Waits until the clock has passed all file stamps | Ordering margin could be smaller than a clock step that the check misses |
| V6 | Fifth run of both studies | Ordering margin of 2 ms; clock offset read before the provisioning time | R could type the probe into a root session of the agent; root could be lost and regained below q |
| **V7** | **All Study C results in the paper** | Record of submissions, root without a gap, two readings, situation N8 | None known |

## Earlier runs, superseded

- **V6, both studies.** Eleven situations, 704 collections each. In these eleven situations V7 gives the same verdicts of the complete method at every threshold in all 352 conditions of each study. Data: `../live_study/round5/` and `../live_study/separate_kernel/run5_no_submission/`.

- **V2, virtual machines.** 1 of 56 exposed collections (false claim, R faulty, O honest, end-to-end) passed the anchored session view: N7 with R and H, first repetition. File times lagged the clock by up to 6.8 ms. One target was lost after two collections slower than 18 s, which leaves 702 collections. Data: `../live_study/separate_kernel/run1_time_gap/`.
- **V3, virtual machines.** A fixed pause of 0.1 s after provisioning. No such case occurred, but the pause is not a bound. Data: `../live_study/separate_kernel/run2_pause/`.
- **V4, both studies.** The container study gave the same results as V5. In the virtual machines, 7 of 352 targets lost the anchored session view although nothing had been changed (P1 with none, U, H, A+U; P3 with A+U; in N4 with A+U and A+R only the variant without program check was affected). Certified true claims at f = 1 were therefore 1 of 4, 3 of 20 and 0 of 40, instead of 2, 4 and 2. No complete-method decision on a false claim differed. Likely cause: the guest kernel sets its clock from the hardware clock, which has a resolution of one second, while it starts. This can move the time back by almost a second, and files unpacked before then carry a stamp later than the provisioning time. In 24 further starts the C library had such a stamp in 9. The stamps of the study itself were not recorded, so the cause is inferred. Data: `../live_study/round3/` and `../live_study/separate_kernel/run3_clock_step/`.
- **Repair in V5.** Provisioning waits until the clock has passed the newest stamp on the file system. In 48 further starts, 26 had stamps ahead of the clock (by up to 721 ms) before this step, and no unchanged file was late after it. A first form of the repair skipped files of the lower overlay layer and failed this test (22 of 48), so it was corrected before any study was run. In the final replication 185 of 384 targets had such stamps (up to 592 ms ahead), and both repetitions agree in every condition.
- **V5, both studies.** Same degree and accepted items as V6 in every condition. Replaced because of the ordering margin (see above). Data: `../live_study/round4/` and `../live_study/separate_kernel/run4_no_margin/`.
- **V1 to V3** accepted any marked root program. Their f = 1 results do not include the attack in N4 with a faulty agent, which defeats those rules.
