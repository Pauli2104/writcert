# downloads the 1,440 public traces of Study A at the pinned revision and checks every file against analysis/manifest.csv
# usage: python dataset/get_dataset.py [--limit N] [--out FOLDER]      about 150 MB; can be stopped and started again
import argparse, concurrent.futures as cf, csv, hashlib, json, os, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REV = '5dba67dfd4c16da78a720c16f01e93820cb3471c'      # the same revision as in analysis/load.py
URL = 'https://huggingface.co/datasets/sailab-vienna/privesc-llm-evals/resolve/' + REV + '/'


def long_path(p):
    """some trace names exceed the 260 characters that Windows allows by default"""
    p = os.path.abspath(p)
    return '\\\\?\\' + p if os.name == 'nt' and not p.startswith('\\\\') else p


def digest(raw):
    return hashlib.sha256(json.dumps(json.loads(raw), sort_keys=True).encode()).hexdigest()


def fetch(path, want, out):
    target = long_path(os.path.join(out, *path.split('/')))
    if os.path.exists(target):
        with open(target, 'rb') as f:
            try:
                if digest(f.read()) == want:
                    return 'present'
            except ValueError:
                pass                                   # incomplete file: download again
    for attempt in range(6):
        try:
            with urllib.request.urlopen(URL + urllib.parse.quote(path), timeout=60) as r:
                raw = r.read()
            break
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            code = getattr(e, 'code', None)
            if attempt == 5 or (code is not None and code != 429 and code < 500):
                raise SystemExit(f'Download failed: {path}: {e}')
            time.sleep(60 if code == 429 else 2 ** attempt)   # 429: the server asks us to slow down
    if digest(raw) != want:
        raise SystemExit(f'Checksum differs, file not saved: {path}')
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, 'wb') as f:
        f.write(raw)
    return 'downloaded'


def main():
    a = argparse.ArgumentParser(description='Download and verify the traces of Study A.')
    a.add_argument('--limit', type=int, help='only the first N traces, to test the connection')
    a.add_argument('--out', default=os.path.join(HERE, 'privesc-llm-evals'), help='target folder')
    a = a.parse_args()
    with open(os.path.join(HERE, '..', 'analysis', 'manifest.csv'), encoding='utf-8', newline='') as f:
        rows = [(r['path'], r['sha256_canonical_json']) for r in csv.DictReader(f)][:a.limit]
    count = {'present': 0, 'downloaded': 0}
    with cf.ThreadPoolExecutor(8) as ex:
        for i, state in enumerate(ex.map(lambda r: fetch(*r, a.out), rows), 1):
            count[state] += 1
            if i % 200 == 0 or i == len(rows):
                print(f'{i} of {len(rows)} traces checked', flush=True)
    print(f"{count['downloaded']} downloaded, {count['present']} already present. All checksums match.")


if __name__ == '__main__':
    main()
