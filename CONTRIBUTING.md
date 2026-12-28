# Contributing

The most useful contribution is a false claim that WRIT certifies at f = 1 while assumptions I1 to I4 hold. Seven versions of the rules exist because attacks of this kind were found in the first six.

**Reporting such a case.** Open an issue with the faulty principal, what it does, which evidence items are accepted, and why the claim is false. A new situation in `live_study/image/` or a world in `live_study/model_check.py` is ideal, but a clear description is enough.

**Changing the code**

1. Run `python check.py --full` before and after the change.
2. `live_study/image/`, `run_live.py` and the scripts in `separate_kernel/` produced the published data. A change there is a new version: archive the present one as in `round5/`, rerun both studies, and add the new fingerprints to `live_study/VERSIONS.md`. Until then the fingerprint check fails, which is intended.
3. Do not edit recorded data (`trials*.json` and the CSV files).

**Scope.** Run attacks only on the containers and virtual machines that the scripts create. Do not send data from real engagements.
