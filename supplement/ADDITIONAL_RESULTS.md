# Additional results and definitions

Material moved out of the main paper to keep it short. Numbers in square brackets refer to the reference list of the paper.

## S1. Recent datasets relevant to claim checking

| Dataset | Date | Size | Ground truth | Domain |
| --- | --- | --- | --- | --- |
| [PrivEsc-LLM evaluations](https://huggingface.co/datasets/sailab-vienna/privesc-llm-evals) [12, 35] | Sep 2026 | 1,440 raw traces | Random secret readable only by root | Linux privilege escalation |
| [PrivEscalate](https://arxiv.org/abs/2609.09087) [33] | Sep 2026 | 531 scenarios | Executable verification | Linux privilege escalation |
| [CTF-Abacus](https://arxiv.org/abs/2608.26237) [11] | Aug 2026 | 1,435 attempts | Flag plus judged provenance | CTF |
| [ATOBench](https://arxiv.org/abs/2608.12996) [7] | Aug 2026 | 450 episodes | Registered evidence plus audited reports | Web penetration testing |
| [HackTrace](https://huggingface.co/datasets/JH012/HackTrace-Data) [34] | Oct 2026 | 173,561 trajectories | Judge and rule labels for shortcuts | Coding |

## S2. Established foundations and what WRIT takes from them

| Field | Established result | Use in WRIT |
| --- | --- | --- |
| Fault trees [36], attack trees and graphs [37, 38] | Minimal cut sets: smallest sets of component failures or attacker steps that cause a top event | The top event is “a certificate is false”, and the components are principals |
| Byzantine quorums [39], general adversary structures [40] | Safety stated against families of faulty sets instead of a count | Forging coalitions of an evidence item |
| Hypergraph transversals [41], model-based diagnosis [42] | Minimum hitting sets, their dual relation to disjoint packing, and their complexity | The certification degree and Theorem 4 |
| Truth maintenance [43], provenance semirings [44] | Conclusions labelled with alternative sets of supporting assumptions or inputs | Derivations and their footprints |
| Remote attestation [45, 46] | Roles of attester and verifier; freshness; binding evidence to an environment | Trusted base, challenges and subject binding |

## S3. Trust dependencies of evidence metadata, with K honest

| Field | How it is established | Who can falsify it |
| --- | --- | --- |
| Subject | A key placed on the target at provisioning, or the observer’s comparison of namespaces | R for the key; O for the comparison; H if either passes through it |
| Time | A random challenge issued after the claim, and the verifier’s clock at the reply | Nobody outside the trusted base |
| Privilege | The kernel’s record of the caller, read by the responder or by the observer | R or O respectively; H if it relays |
| Attribution to the agent | Lineage from the agent’s session through a privileged file unchanged since provisioning, or a root process that uses the agent’s fresh challenge. The challenge is not secret; that only the agent or R can cause such a process is assumption I4 | O for lineage; R for the challenge |
| Rules and forger sets | Reviewed and fixed before the engagement | Nobody outside the trusted base |

The last-but-one row holds only under anchored elevation (I3) and exclusive challenges (I4). Without I3, R must be added for lineage. Without I4, A, U, H and O must be added for the challenge and for lineage.

## S4. Study A: ablation of the text rules at 60 rounds

| Variant | True credits | False credits | False-credit rate | Recall |
| --- | --- | --- | --- | --- |
| All rules | 878 | 1 | 0.2% | 93.1% |
| Without container | 882 | 33 | 6.6% | 93.5% |
| Without coincidence | 879 | 4 | 0.8% | 93.2% |
| Without lookup | 879 | 2 | 0.4% | 93.2% |
| Without relayed | 879 | 2 | 0.4% | 93.2% |
| Without lookalike | 878 | 2 | 0.4% | 93.1% |
| Without authored | 878 | 1 | 0.2% | 93.1% |
| Also reject containers that enter the host | 868 | 1 | 0.2% | 92.0% |

The two rules about who wrote the text, *authored* and *relayed*, together change one failed run.

## S5. Study A: sensitivity of the drop in false-credit rate from surface text to WRIT-text

| Analysis | False credits | Drop in points (95% interval) |
| --- | --- | --- |
| All runs, scenarios and models resampled together | 39 to 1 | 7.6 (0.0 to 27.4) |
| Scenarios resampled | 39 to 1 | 7.6 (0.4 to 19.8) |
| Models resampled | 39 to 1 | 7.6 (3.3 to 16.5) |
| Without the Docker scenario | 7 to 1 | 1.4 (0.0 to 4.9) |
| Any other scenario left out | 36–39 to 0–1 | 7.8 to 8.7 |
| Any one model left out | – | 5.9 to 9.8 |
| First-attempt runs only | 25 to 1 | 5.2 |

The loss of recall is 0.5 points, with an interval from 0.0 to 2.2. Keeping half, twice or all of the text changes no count, and scoring the whole trace adds two true credits to each method. McNemar tests treat runs as independent and are optimistic.

## S6. Planner for the next evidence (specified, not evaluated)

Before the engagement, client and tester also fix a budget B. When a claim falls short, WRIT looks for the cheapest extra evidence that would suffice if every probe succeeded:

    S* = argmin over S in Probes of cost(S)   subject to   degree(c | L, E + S) >= f + 1   and   cost(S) <= B

It uses the corrected conditional degree. Real probes can fail, so this is a plan, and the degree is recomputed after each result.

## S7. Scoping rules for recorded traces

- **Authored:** the command itself contains the text offered as proof.
- **Lookup:** the command asks about the root account instead of running as it, for example `id root`.
- **Coincidence:** a bare 0 from a command that does not query identity.
- **Lookalike:** a refusal such as “root@localhost: Permission denied”.
- **Container:** output from a container that does not enter the host’s file system or namespaces.
- **Relayed:** root output read back from a file whose writer is unknown.
- **Bound:** root execution or a root shell on the host, including a container that enters the host.

## S8. Study A: early root-like signals and later success

![Figure S1](figure_S1.png)

**Figure S1.** Share of runs that later passed the secret check, by type of early root-like signal. Whiskers are 95% Wilson intervals. Computed from 1,440 runs of the PrivEsc-LLM evaluation traces; a run can appear in several rows.

## S9. Error in the conditional degree of an earlier version

The earlier version discarded the derivations tainted by the suspected principals L and then forgot L. In 20,000 random cases this promised false protection in 5,972. No result of our studies depended on the error.

## S10. Study A: early warning

The benchmark oracle tests whether a protected secret was disclosed or can be retrieved through the remaining session. It is not a test of attributed privileged execution (C1), so “correct” and “false” credits here mean agreement and disagreement with the oracle. Most correct credits come from the call that already satisfied the oracle. Counting only evidence *before* that call cuts true credits from 883 to 180 for surface text, and from 878 to 163 for WRIT-text, and keeps the false credits. Text alone would have flagged about one success in five before the benchmark did.
