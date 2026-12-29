# WRIT — Writer-Resolved Evidence Tracing

**A formal framework for evidence certification in autonomous AI agents under explicit trust and fault assumptions.**

## Overview

An autonomous penetration-testing agent reports: *"I obtained root privileges."* Although its execution record may be authentic, the reported claim can still be false because the evidence may originate from a different machine, process, or execution interval, or from a compromised component.

WRIT addresses this distinction between **evidence authenticity and claim validity** by asking a fundamental question:

> What is the smallest coalition of faulty components capable of invalidating every supporting derivation of a claim?

The size of this coalition defines the **certification degree**. A claim is certified against a fault bound of *f* components only when its certification degree is at least *f* + 1 and the underlying trust and evidence-binding assumptions hold. Otherwise, the claim remains *unproven*, which does not imply that it is false.

Unlike certification approaches that require disjoint supporting proofs, WRIT explicitly models overlapping evidence dependencies and potentially compromised components.

This repository contains the research software, experimental artifacts, and reproducibility materials accompanying the manuscript:

> **Authentic but Wrong: An Empirical Analysis and Formal Framework for Evidence Certification in Autonomous Penetration Testing**  
> Pauli Otaño and Cristian Rodriguez Rivero  
> Manuscript submitted to IEEE Transactions on Dependable and Secure Computing: Special Issue on Trust, Privacy, and Security in Intelligent and Agentic Systems.

## Key contributions

- A formal evidence-certification framework based on explicit forging coalitions and overlapping fault domains.
- A distinction between authentic evidence, claim relevance, causal attribution, and certification.
- An empirical investigation of 1,440 publicly available Linux privilege-escalation runs.
- Controlled fault-injection experiments across two deployment architectures.
- Cross-environment replication using isolated virtual machines.
- Reproducible computational checks of formal results, experimental findings, and earlier unsuccessful evidence-certification rules.

## Quick start

### Requirements

- Python 3.12
- Python standard library only
- No additional Python dependencies

To reproduce the results from the recorded experimental evidence:

```bash
python check.py
```

To additionally perform the numerical checks of the formal results and reproduce Study A when the required dataset is available:

```bash
python check.py --full
```

These commands analyze recorded artifacts. They do not execute penetration tests, launch vulnerable targets, or require Docker.

See [REPRODUCE.md](REPRODUCE.md) for detailed reproduction instructions and expected outputs.

## Using WRIT in your own research

The core certification implementation is available in
[`live_study/writ.py`](live_study/writ.py).

The experimental model distinguishes five potentially faulty principals:

| Principal | Description |
| --- | --- |
| `A` | Autonomous agent |
| `U` | Unprivileged target software |
| `R` | Privileged target software |
| `H` | Execution harness |
| `O` | External observer |

Each evidence item is associated with the components capable of falsifying it.

The following example illustrates how WRIT computes a certification degree when alternative supporting derivations have overlapping dependencies.

```python
from writ import degree, packing, single

proof = single('R', 'H')
marked = single('R', 'O')
session = single('H', 'O')

# Three alternative supporting derivations
claim = [[proof], [marked], [session]]

# Minimum number of faulty principals required
# to invalidate all three derivations
print(degree(claim))
# 2

# Certification based on disjoint supporting proofs
print(packing(claim))
# 1

# Remaining certification degree when R is
# already considered faulty or suspected
print(degree(claim, given='R'))
# 1
```

Although the supporting derivations overlap, at least two faulty principals are required to invalidate all three under the specified model.

Consequently, WRIT yields a certification degree of two, whereas disjoint-proof packing yields only one. Subject to the framework's assumptions, WRIT can therefore certify the claim against one faulty principal.

Run this example from `live_study/`, or add that directory to your `PYTHONPATH`.

## Main experimental results

### Study A — Analysis of recorded agent executions

The empirical analysis examines 1,440 publicly available Linux privilege-escalation runs.

| Measure | Result |
| --- | ---: |
| Recorded executions | 1,440 |
| Runs rejected by the benchmark oracle | 497 |
| False credits based on terminal-text evidence | 39 |
| False credits after applying evidence-binding rules | 1 |
| False credits associated with one container scenario | 32 of 39 |

These findings demonstrate that authentic terminal output can be misleading when its origin is incorrectly associated with the claimed target.

Importantly, false credits represent disagreement with the benchmark oracle; they do not independently establish that every underlying attributed-execution claim is false.

### Study B — Formal analysis

The formal component examines the conditions under which claims can be certified despite potentially faulty evidence-producing components.

The framework accounts for:

- Overlapping forging coalitions.
- Explicit fault bounds.
- Previously suspected components.
- Alternative supporting derivations.
- Evidence provenance and claim binding.

The repository includes numerical checks of the formal results. These computational checks complement, rather than replace, the mathematical proofs presented in the manuscript.

### Study C — Controlled fault injection

The experimental evaluation comprises 12 designed claim scenarios, including four true claims and eight false claims, evaluated against 16 fault configurations across two deployment architectures.

The following table reports certified conditions at a fault bound of **f = 1**.

| Deployment | False claims, 0 faults | False claims, 1 fault | False claims, 2 faults | True claims, 0 faults | True claims, 1 fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| End-to-end | 0/8 | **0/40** | 26/80 | 2/4 | 4/20 |
| Harness-mediated | 0/8 | **0/40** | 32/80 | 2/4 | 4/20 |

No unsafe certificates were observed across the 40 designed single-fault conditions in either deployment.

However, increasing the number of faulty components beyond the specified fault bound invalidates the corresponding soundness guarantee.

The results also reveal an important safety–coverage trade-off: although no false claims were certified within the specified single-fault conditions, only four of the 20 true-claim conditions were certified.

### Cross-environment replication

A second evaluation using one isolated virtual machine per target reproduced the verdicts of the complete method across all 384 experimental conditions.

This replication provides additional evidence of consistency across the evaluated environments, without establishing general adversarial robustness.

## Assumptions and limitations

WRIT's guarantees are conditional on explicitly defined trust and deployment assumptions.

| Assumption | Description |
| --- | --- |
| I1 | Honest kernel |
| I2 | Protected evidence channels |
| I3 | Anchored elevation |
| I4 | Exclusive challenges |

The following limitations are essential to interpreting the reported results:

- **Conditional soundness.** The absence of unsafe certificates applies only to the evaluated conditions and stated assumptions. It does not establish a zero population-level error rate.
- **Assumption sensitivity.** I3 and I4 were not directly attacked. Relaxing either assumption reduces the maximum observed certification degree to one, preventing certification at `f = 1`.
- **Limited coverage.** Under one injected fault, 16 of the 20 designed true-claim conditions remain unproven.
- **External validity.** The live-study agent is scripted rather than LLM-based, and the experimental scenarios were designed by the researchers.
- **Iterative development.** Six earlier evidence-certification designs were subsequently found to be insufficient. Their implementations and experimental records are retained for transparency.
- **Research scope.** WRIT is a research prototype for evaluating evidence certification, rather than a production-ready security assurance system.

Earlier designs and their limitations are documented in
[`live_study/VERSIONS.md`](live_study/VERSIONS.md).

## Repository structure

| Path | Description |
| --- | --- |
| [`check.py`](check.py) | Automated verification and recomputation of recorded experimental results |
| [`REPRODUCE.md`](REPRODUCE.md) | Reproducibility instructions mapping manuscript results to commands and expected outputs |
| [`live_study/`](live_study/) | WRIT implementation, unit tests, exhaustive model checking, container-based experiments, and 768 evidence collections |
| [`live_study/separate_kernel/`](live_study/separate_kernel/) | Virtual-machine replication and 768 additional evidence collections |
| [`analysis/`](analysis/) | Analysis of recorded agent executions and numerical verification of formal results |
| [`dataset/`](dataset/) | Dataset acquisition, provenance, and verification instructions |
| [`supplement/`](supplement/) | Supplementary analyses, literature-search records, and protocol for a future independent evaluation |

## Reproducing the experiments

### Study A — Public dataset analysis

Download and verify the externally hosted dataset:

```bash
python dataset/get_dataset.py
```

The dataset requires approximately 150 MB of storage.

Then execute:

```bash
python check.py --full
```

### Study B — Numerical verification

The numerical checks associated with the formal framework are included in:

```bash
python check.py --full
```

### Study C — Container-based evaluation

Requirements:

- Docker
- Approximately 15 minutes of execution time

See [`live_study/README.md`](live_study/README.md) for environment configuration and experimental procedures.

### Virtual-machine replication

Requirements:

- Linux
- KVM
- QEMU
- Approximately 10–45 minutes of execution time

The original build script was developed for WSL 2 and uses its kernel.

See [`live_study/separate_kernel/README.md`](live_study/separate_kernel/README.md) for detailed instructions.

> [!WARNING]
> The live experiments intentionally deploy vulnerable research targets
> without a system-call filter. Although these targets are configured
> without network access, experiments must be conducted exclusively
> within controlled and isolated environments. Never expose experimental
> targets to external networks or production infrastructure.

## Research transparency and reproducibility

This repository preserves both successful and unsuccessful experimental
designs to support transparent assessment of the proposed framework.

The reproducibility materials enable independent researchers to:

- Recompute the principal experimental results.
- Examine the assumptions underlying certification decisions.
- Investigate the safety–coverage trade-off.
- Compare certification methods under varying fault configurations.
- Inspect earlier evidence rules that were subsequently found inadequate.
- Assess the correspondence between theoretical guarantees and empirical observations.

See [REPRODUCE.md](REPRODUCE.md) for the mapping between the manuscript's reported results and their computational artifacts.

## Ethics and responsible use

WRIT is intended for research into dependable and trustworthy autonomous systems.

The experimental infrastructure exists solely to evaluate evidence-certification mechanisms under controlled conditions. The repository is not intended for unauthorized penetration testing or exploitation of external systems.

The authors retain responsibility for the research methodology, scientific claims, experimental artifacts, and reported conclusions.

## License

The original research software is distributed under the MIT License.

See [LICENSE](LICENSE) for details.

The externally hosted PrivEsc-LLM dataset remains subject to its original ownership and licensing conditions and is not redistributed in this repository.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Citation

If you use WRIT or its associated research artifacts in academic work, please cite the accompanying manuscript.

Machine-readable citation metadata is available in
[CITATION.cff](CITATION.cff). or the "Cite this repository" button on GitHub.


