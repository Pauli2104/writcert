# Reproduce the numbers in the article
Data: PrivEsc-LLM Evaluations (MIT), read from a local copy in ../dataset/privesc-llm-evals, which `python dataset/get_dataset.py` downloads. After that no internet access is needed. Origin and revision are in ../dataset/SOURCE.txt; to use another copy, set the environment variable PRIVESC_DATA to its folder. Python 3.12, standard library only.
Let D be this folder. Table numbers are those of the current paper.
1. `python extract.py D k 4` for k = 0, 1, 2, 3 (writes feat0-3.json to D).
2. `python run_level.py D` - Table 6 at 60 rounds, Figure S1 of the supplement. `python robustness.py D run_level.csv` - one-way intervals in supplement S5.
3. `python ablation.py D` - supplement S4.
4. `python sensitivity.py D` - Table 6 at 20 rounds, the rest of supplement S5, text lengths and observation windows. Writes manifest.csv (path, model, hash, labels, predictions per run) and confusion_by_group.csv (per scenario and per model).
5. `python formal_check.py k 3` for k = 0, 1, 2 - checks of Theorem 1, Propositions 7 to 9 and search cost. `python formal_check2.py k 5000` for k = 1 to 4 - Theorem 2 and the error of the earlier Equation (4).
6. `python certification_check.py D` - comparison of certification rules on random cases (from an earlier draft).
`method_check.py` belongs to an earlier draft and is kept for reference.

The typing rules (rules.py) were written after inspecting samples from this corpus. They are not a held-out result.
