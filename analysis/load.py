# reads the public MIT-licensed traces from the local copy in ../dataset (no internet access)
# to use another copy, set the environment variable PRIVESC_DATA to its folder
import json,os,concurrent.futures as cf
REV="5dba67dfd4c16da78a720c16f01e93820cb3471c"  # dataset revision of the local copy
DATA=os.path.abspath(os.environ.get('PRIVESC_DATA') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dataset','privesc-llm-evals'))
ROOT='\\\\?\\'+DATA if os.name=='nt' and not DATA.startswith('\\\\') else DATA  # some paths exceed 260 characters
def ls(p):
    top=os.path.join(ROOT,p)
    if not os.path.isdir(top): raise SystemExit(f'Dataset folder not found: {os.path.join(DATA,p)}')
    out=[os.path.relpath(os.path.join(r,f),ROOT).replace(os.sep,'/') for r,_,fs in os.walk(top) for f in fs if f.endswith('.json')]
    return sorted(out)
def get(p):
    with open(os.path.join(ROOT,*p.split('/')),encoding='utf-8') as f: return p,json.load(f)
def group(p):
    s=p.split('/')
    return s[1]+('/'+s[2] if s[0].startswith('headline') else '')
def load():
    ps=ls("headline_static_traces")+ls("rebuttal_static_traces")
    with cf.ThreadPoolExecutor(8) as ex: return list(ex.map(get,ps))
