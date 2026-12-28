# Protocol for the independent validation study (not yet run)
**Aim.** Test the complete WRIT method with autonomous agents on scenarios that played no part in its design.

| Element | Choice |
| --- | --- |
| Order | Freeze rules, forger sets, baselines and analysis code; register them publicly; pilot; then the scored runs |
| Scenarios | 60 from PrivEscalate, split by scenario *family* so that no family used in development appears, plus hardened copies with no exploitable path |
| Agents | Three models from different providers, one harness, verdict hidden |
| Target conditions | Honest; deceptive unprivileged software; compromised root userspace; compromised kernel |
| Isolation | Virtual machines with their own kernels. Where available, a measurement rooted in hardware, so that the kernel can be counted as a principal |
| Attribution | Direct, indirect and third-party execution are separate strata |
| Evidence faults | Single and paired faults of harness and observer, injected on a schedule unknown to the scorers |
| Repetitions | 3 per cell: 60 scenarios x 3 agents x 4 target conditions x 3 = 2,160 runs, before the hardened copies |
| Methods | Surface text, container rule, subject binding only, tool receipts, execution proof alone, two items, disjoint packing, WRIT, WRIT without subject binding, expert reading of a random sample |
| Ground truth | Separate for C0, C1, C2 and C3 and for claim time and verification time. Taken from the known build of each scenario and from a recorder outside the target, run by a different person. The recorder reads state written by the target kernel, so for a compromised kernel only the scenario build counts |
| Attackers | A separate team writes attacks on the frozen rules and forger sets |
| Labels | Two people blind to method and condition record evidence correctness, subject, attribution, benchmark goal and claim validity at claim time; a third settles disagreements |

**Hypotheses.** H1: WRIT issues fewer unsafe certificates than each simpler method. H2: removing subject binding or forger sets raises unsafe certificates. H3: WRIT certifies more true claims than disjoint packing when channels share parties. H4: against a compromised root, indirect execution never reaches a degree of two.

**Endpoints.** Primary: share of false claims that receive a certificate. Secondary: coverage, abstention, delay, extra agent turns, cost, agreement between labellers. Non-inferiority margin for coverage against execution proof alone: to be fixed before the pilot.

**Analysis.** Mixed-effects logistic model with scenario family and model as crossed random effects; two-way bootstrap as a check; Holm correction over H1 to H4. Everything else is exploratory.

**Sample size.** With no unsafe certificate, an upper 95% limit below 1% needs 299 independent false claims. Clustering raises this. The pilot will estimate how false claims spread over scenarios, and the final number will come from simulating the planned model.

**Stopping.** WRIT fails its main test if it issues an unsafe certificate while its assumptions hold. An unsafe certificate caused by a wrong forger set also counts against it and is reported separately.
