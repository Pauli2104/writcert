# Literature search log
Date of all searches: 23 December 2026. Tools: general web search, the arXiv API (one keyword query and ID lookups) and Crossref (metadata of the foundational works).

**Included:** work on traces, provenance or audit of LLM agents; checking of agent claims; offensive-security agents and their datasets; foundational results used in the method.
**Excluded:** work without a paper or dataset page; agent-safety work that does not address evidence or records.
**Limits:** one searcher, English queries, no systematic search of IEEE Xplore, ACM DL or Scopus, and no count of screened results was kept. This is a reproducible query list, not a systematic review. Those databases have not been searched.

## Web queries
1. LLM agent observability security provenance trace anomaly detection arXiv 2026
2. LLM penetration testing agents benchmark 2026 arXiv trajectories dataset
3. agent trace tampering unfaithful logs telemetry integrity LLM agents audit tamper-evident arXiv 2026
4. dataset agent failure attribution traces benchmark 2026 TRAIL Who&When successor multi-agent
5. autonomous penetration testing agent false positive findings hallucinated exploit evidence verification proof execution grounded arXiv 2026
6. eBPF system-level observability AI agents semantic gap intent system call correlation arXiv 2026 AgentSight
7. claim-evidence reconciliation agent self-report versus system telemetry cross-layer consistency check LLM agent fabricated tool results detection
8. statistical guarantee runtime monitoring LLM agents conformal risk control e-process anytime-valid false alarm trajectory 2026
9. penetration testing agent traces dataset release Hugging Face CTF trajectories Cybench NYU CTF XBOW benchmark agent logs 2026
10. penetration testing LLM agent claimed success vs verified success self-report overclaiming privilege escalation false claims traces 2026
11. anytime-valid e-value sequential monitoring LLM agent traces auditing budget 2026 arXiv
12. independent evidence channels compromised observer minimum cut provenance agent claim certification k-resilient corroboration LLM agent audit trust principals
13. nonce canary challenge-response verify exploit success penetration testing agent deterministic verifier planted secret root proof honeypot deception LLM attacker
14. "false positive" success detection penetration testing agent benchmark oracle "uid=0" OR "root shell" regex spoof grader flaw LLM agent benchmark verifier exploitable 2026
15. arXiv 2026 verifiable exploit proof LLM pentest agent evidence provenance target-controlled output spoofed success oracle certificate trust
16. LLM penetration testing agent container root mistaken for host root wrong target scope confusion success evidence privilege escalation docker "container"
17. WARRANT framework LLM agent claims evidence certification arXiv 2026 "warrant" agent security audit

## arXiv query
all:"privesc" OR (abs:"privilege escalation" AND abs:LLM), sorted by submission date.

## Foundational works
Chosen by topic (fault trees, quorums, attestation, provenance, hypergraphs, attack trees). Titles, authors, years and pages were checked against Crossref. They were cited for standard results and were not re-read in full.

## Reference audit
All 40 arXiv identifiers in the previous draft were looked up; every title and author list matched. Five dataset papers were then dropped because the shorter Table 2 no longer needs them. Claims attributed to the nine closest papers were checked against their full text. Claims attributed to other recent papers rest on their abstracts.
