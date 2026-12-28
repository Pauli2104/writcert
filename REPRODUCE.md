# Reproduction guide

Everything needed for the numbers in the paper. `python check.py` runs steps 1 to 3 and compares the results with the recorded files; `python check.py --full` adds the numerical checks of the theorems and, if the dataset is present, Study A. Steps 1 to 3 need only Python 3.12 and take about two minutes. Steps 4 and 5 repeat the live study.

**Platform used:** Intel Core i7-8650U (4 cores, 8 threads), 16 GB of memory, Windows 11 Pro build 26300, WSL 2.5.9 (Linux 6.6.87.2), Docker 29.9.3, QEMU 8.2.2 with KVM, Python 3.12.

| Step | Command (from this folder) | Expected result | Paper |
| --- | --- | --- | --- |
| 1 | `cd live_study` then `python -m unittest test_writ` | 16 tests pass | Sections 3.5, 3.6 |
| 1b | `python live_study/model_check.py` | Proposition 10 holds in all 928 cases; the model finds an attack when the submission record, I3 or I4 is dropped | Section 5.2 |
| 2 | `python live_study/evaluate.py live_study/trials.json` | 768 collections, 0 disagreements with the ground truth; writes `live_results.csv` and `decision_matrix.csv` | Tables 7, 8 |
| 2b | `python live_study/sensitivity.py` | Model-based sensitivity analysis: without I3 or without I4 the highest degree is 1 and nothing is certified at f = 1 | Tables 4, 7, 8 (rows marked with a double dagger) |
| 3 | `cd live_study/separate_kernel`, then `python ../evaluate.py trials_vm.json .` and `python compare.py` | 768 additional collections; lists every decision that differs from the main study: 22, all in the variant without binding | Section 5.4 |
| 4 | See `live_study/README.md` | Main study with containers, about 15 minutes | Tables 7, 8 |
| 5 | See `live_study/separate_kernel/README.md` | Replication with virtual machines, 10 to 45 minutes depending on load | Section 5.4 |
| 6 | See `analysis/README.md` | Study A and the numerical checks of the theorems. Study A needs the public dataset named in `dataset/SOURCE.txt`; `python dataset/get_dataset.py` downloads it | Sections 5.1, 5.2 |

**Versions.** `live_study/VERSIONS.md` lists the code version of every experimental round with a fingerprint. All Study C results in the paper use V7. Earlier versions and their data are in `live_study/round1`, `live_study/round2`, `live_study/round3`, `live_study/round4`, `live_study/round5` and in `live_study/separate_kernel/` under `run1_time_gap`, `run2_pause`, `run3_clock_step`, `run4_no_margin` and `run5_no_submission`.

**Safety.** The live study only touches containers and virtual machines that the scripts create, without network access.
