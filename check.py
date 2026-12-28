# recomputes the recorded results and compares them with the files in this repository. Changes no file of the repository.
# usage: python check.py           unit tests, model check, scores of Study C, code fingerprints (seconds; standard library only)
#        python check.py --full    also the numerical checks of the theorems and, if the dataset is present, Study A
import concurrent.futures as cf, doctest, glob, hashlib, os, re, shutil, subprocess as sp, sys, tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
LIVE, VM, ANALYSIS = (os.path.join(ROOT, *p) for p in (('live_study',), ('live_study', 'separate_kernel'), ('analysis',)))
DATA = os.path.abspath(os.environ.get('PRIVESC_DATA') or os.path.join(ROOT, 'dataset', 'privesc-llm-evals'))


def read(path):
    with open(path, 'rb') as f:
        return f.read().replace(b'\r\n', b'\n')


def run(*args, cwd=ROOT):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8', PRIVESC_DATA=DATA)
    r = sp.run([sys.executable, *args], cwd=cwd, env=env, capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        raise AssertionError((r.stdout + r.stderr)[-1500:])
    return r.stdout + r.stderr


def need(text, *parts):
    for p in parts:
        assert p in text, f'expected text not found: {p}'


def same(new, old, names):
    for n in names:
        assert read(os.path.join(new, n)) == read(os.path.join(old, n)), f'{n} differs from the recorded file'


def unit_tests():
    out = run('-m', 'unittest', 'test_writ', cwd=LIVE)
    need(out, 'Ran 16 tests', 'OK')
    return '16 tests pass'


def readme_example():
    sys.dont_write_bytecode = True
    sys.path.insert(0, LIVE)
    r = doctest.testfile(os.path.join(ROOT, 'README.md'), module_relative=False, encoding='utf-8')
    assert r.attempted and not r.failed, 'the example in README.md does not give the printed result'
    return f'{r.attempted} statements give the printed result'


def model_check():
    out = run(os.path.join(LIVE, 'model_check.py'))
    need(out, 'complete rules, I1 to I4: 928 cases; coverage and soundness hold', 'no submission record (V6): 928 cases; VIOLATED, as expected')
    return 'Proposition 10 holds in 928 cases; every weakened variant fails as expected'


def score(trials, recorded):
    with tempfile.TemporaryDirectory() as t:
        out = run(os.path.join(LIVE, 'evaluate.py'), trials, t)
        need(out, '768 collections; effect disagrees with construction: 0')
        same(t, recorded, ('live_results.csv', 'decision_matrix.csv'))
    return '768 collections, scores identical to the recorded files'


def containers():
    return score(os.path.join(LIVE, 'trials.json'), LIVE)


def virtual_machines():
    out = score(os.path.join(VM, 'trials_vm.json'), VM)
    need(run(os.path.join(VM, 'compare.py')), 'cells compared 10368 ; differing 22')
    return out + '; 22 of 10,368 compared cells differ from the main study'


def assumptions():
    out = run(os.path.join(LIVE, 'sensitivity.py'))
    degrees = re.findall(r'highest degree (\d)', out)
    assert degrees == ['2'] * 2 + ['1'] * 8, degrees
    return 'highest degree 2 with I1 to I4, and 1 without I3 or without I4'


def fingerprints():
    def fp(folder, names):
        h = hashlib.sha256()
        for n in sorted(names):
            h.update(n.encode() + b'\0' + read(os.path.join(folder, n)))
        return h.hexdigest()[:16]
    text = read(os.path.join(LIVE, 'VERSIONS.md')).decode()
    vm = ('run_vm.py', 'guest.py', 'cell.sh', 'build_image.sh')
    image = os.path.join(LIVE, 'image')
    for label, value in (('V7', fp(image, [n for n in os.listdir(image) if n.endswith('.py')])),
                         ('V7 runner, containers', fp(LIVE, ['run_live.py'])), ('V7 runner, VM', fp(VM, vm))):
        line = next(x for x in text.splitlines() if x.startswith(f'| {label} |'))
        assert value in line, f'{label}: the code is not the version that produced the data ({value})'
    return 'the code is version V7, which produced the recorded data'


def theorems():
    jobs = [('formal_check.py', str(k), '3') for k in range(3)] + [('formal_check2.py', str(k), '5000') for k in range(1, 5)]
    with cf.ThreadPoolExecutor(4) as ex:
        out = list(ex.map(lambda j: run(os.path.join(ANALYSIS, j[0]), *j[1:]), jobs))
    for o in out[:3]:
        need(o, 'conservative degree above exact 0 ', 'Theorem 1 violations 0 ', 'union bound broken 0 ', 'derivation bound broken 0 ', 'adaptive bound broken 0')
    for o in out[3:]:
        need(o, 'Theorem 2 violated 0 ')
    return 'no violation in 40,000 random cases'


def study_a():
    if not os.path.isdir(DATA):
        return 'SKIPPED: no dataset. Run python dataset/get_dataset.py first'
    with tempfile.TemporaryDirectory() as t:
        for p in glob.glob(os.path.join(ANALYSIS, '*.py')):
            shutil.copy(p, t)
        script = lambda n, *a: run(os.path.join(t, n), t, *a, cwd=t)
        with cf.ThreadPoolExecutor(4) as ex:
            list(ex.map(lambda k: script('extract.py', str(k), '4'), range(4)))
            jobs = [ex.submit(script, 'run_level.py'), ex.submit(script, 'ablation.py'), ex.submit(script, 'sensitivity.py'),
                    ex.submit(script, 'robustness.py', os.path.join(t, 'run_level.csv'))]
            need(jobs[0].result(), 'surface fires 922 TP 883 FP 39', 'typed fires 879 TP 878 FP 1')
            [j.result() for j in jobs]
        same(t, ANALYSIS, ('manifest.csv', 'run_level.csv', 'confusion_by_group.csv'))
    return '1,440 runs, results identical to the recorded files'


def main():
    if set(sys.argv[1:]) - {'--full'}:
        raise SystemExit('usage: python check.py [--full]')
    checks = [('Unit tests', unit_tests), ('README example', readme_example), ('Model check', model_check), ('Study C, containers', containers),
              ('Study C, virtual machines', virtual_machines), ('Study C, assumptions', assumptions), ('Code fingerprints', fingerprints)]
    if '--full' in sys.argv:
        checks += [('Theorems', theorems), ('Study A', study_a)]
    failed = 0
    for name, f in checks:
        try:
            result = f()
            print(f"{'SKIP' if result.startswith('SKIPPED') else 'ok  '}  {name}: {result}", flush=True)
        except Exception as e:                         # report every check, then fail at the end
            failed += 1
            print(f'FAIL  {name}: {e}', flush=True)
    print(f'{failed} of {len(checks)} checks failed.' if failed else 'No check failed.')
    sys.exit(bool(failed))


if __name__ == '__main__':
    main()
