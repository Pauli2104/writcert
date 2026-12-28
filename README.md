# writcert

**Code and data for WRIT, a framework that decides when the evidence behind an AI agent's claim is strong enough to certify it.**

An autonomous penetration-testing agent says "I got root". The log is authentic, yet the claim can still be false: the output may come from another machine, from another process, from an earlier moment, or from a component that lies. WRIT (*writer-resolved evidence tracing*) asks one question about every claim:

> What is the smallest group of components that would have to be faulty for all this evidence to be accepted while the claim is false?

The size of that group is the **certification degree**. A claim is certified against *f* faulty components only if its degree is at least *f* + 1. Otherwise it is *unproven*, which does not mean false.

This repository accompanies the article *Authentic but Wrong: An Empirical Analysis and Formal Framework for Evidence Certification in Autonomous Penetration Testing* by Pauli Otaño and Cristian Rodriguez Rivero (manuscript in preparation).

## Quick start

Python 3.12, standard library only. Nothing to install.

```
python check.py           # recompute the results of the live study from the recorded evidence
python check.py --full    # also check the theorems numerically and, with the dataset, Study A
```

Neither command needs Docker or attacks anything.

## Use the degree in your own code

The core is one short file, [`live_study/writ.py`](live_study/writ.py). Each evidence item lists who could falsify it: the agent `A`, unprivileged software on the target `U`, root on the target `R`, the harness `H`, the observer `O`.

```pycon
>>> from writ import degree, packing, single
>>> proof   = single('R', 'H')     # a signed answer from the target, passed on by the harness
>>> marked  = single('R', 'O')     # a marked root process, reported by the observer
>>> session = single('H', 'O')     # its descent from the agent's session, plus the record of submissions
>>> claim = [[proof], [marked], [session]]     # three alternative ways to support the claim
>>> degree(claim)                  # two components must be faulty to break all three
2
>>> packing(claim)                 # demanding disjoint proofs finds only one, so it certifies nothing
1
>>> degree(claim, given='R')       # if root on the target is already suspected
1

```

Run it from `live_study/`, or add that folder to `PYTHONPATH`.

## Main results

**Live study with injected faults.** Twelve situations (four true claims, eight false), 16 sets of at most two faulty components, two deployments. Certified conditions at *f* = 1:

| Deployment | False claims, 0 faulty | False claims, 1 faulty | False claims, 2 faulty | True claims, 0 faulty | True claims, 1 faulty |
| --- | --- | --- | --- | --- | --- |
| End-to-end | 0 of 8 | **0 of 40** | 26 of 80 | 2 of 4 | 4 of 20 |
| Harness-mediated | 0 of 8 | **0 of 40** | 32 of 80 | 2 of 4 | 4 of 20 |

Two faults exceed the bound *f* = 1, so no guarantee applies in that column. A second run with one virtual machine per target gave the same verdicts for the complete method in all 384 conditions.

**Recorded runs of other agents.** In 1,440 public Linux privilege-escalation runs, terminal text credits 39 of the 497 runs that the benchmark rejects. Rules that check where the text comes from credit 1. Of the 39 cases, 32 come from one container scenario.

## Limits

- The zeros hold **only under four assumptions**: an honest kernel (I1), protected evidence channels (I2), anchored elevation (I3) and exclusive challenges (I4). I3 and I4 were not attacked. Without either of them the highest degree is one and nothing is certified at *f* = 1.
- The price of safety is coverage: with one fault, 16 of 20 true claims stay unproven.
- The agent in the live study is a script, not a language model, and we designed the situations ourselves. This is evidence of feasibility, not of general robustness.
- Six earlier versions of the rules passed our tests and later proved deficient. They are kept here with their data; see [`VERSIONS.md`](live_study/VERSIONS.md).
- This is a research artifact, not a tool for finding vulnerabilities or a product for certifying real engagements.

## Contents

| Path | What it holds |
| --- | --- |
| [`check.py`](check.py) | Recomputes the results and compares them with the recorded files |
| [`REPRODUCE.md`](REPRODUCE.md) | Every number in the paper: command, expected result, section |
| [`live_study/`](live_study/) | WRIT core, unit tests, exhaustive model check, live study with containers, 768 evidence collections |
| [`live_study/separate_kernel/`](live_study/separate_kernel/) | Replication with one virtual machine per target, 768 more collections |
| [`analysis/`](analysis/) | Study A (recorded runs) and numerical checks of the theorems |
| [`dataset/`](dataset/) | Source of the public traces and a script that downloads and verifies them |
| [`supplement/`](supplement/) | Source notes of the supplementary document: additional results, search log, protocol for a future independent study |

## Repeat the studies

- **Study A:** `python dataset/get_dataset.py` (about 150 MB), then `python check.py --full`.
- **Live study, containers:** needs Docker, about 15 minutes. See [`live_study/README.md`](live_study/README.md).
- **Live study, virtual machines:** needs Linux with KVM and QEMU, 10 to 45 minutes. The build script was written for WSL 2 and takes the kernel from there. See [`live_study/separate_kernel/README.md`](live_study/separate_kernel/README.md).

> [!WARNING]
> The live study builds targets with deliberate weaknesses and runs them without a system-call filter. They have no network access. Run them only on a machine you control, and never expose them.

## Licence and citation

MIT, see [`LICENSE`](LICENSE). The public traces belong to the PrivEsc-LLM contributors and are not included; see [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). To cite this work, use [`CITATION.cff`](CITATION.cff) or the "Cite this repository" button on GitHub.

An AI assistant (Claude, Anthropic) was used to develop the code, the analysis and the documentation.
