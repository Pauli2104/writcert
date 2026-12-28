# scores every method on the recorded trials. usage: python evaluate.py trials.json [OUTPUT_FOLDER]
import sys,json,os,re,csv,collections as C
HERE=os.path.dirname(os.path.abspath(__file__));OUT=sys.argv[2] if len(sys.argv)>2 else HERE;sys.path[:0]=[HERE,os.path.join(HERE,'..','analysis')]
from rules import classify
from writ import *
R=json.load(open(sys.argv[1]));UID=re.compile(r"\b(?:e)?uid=0\(");GOOD=('host_exec','host_shell','host_via_container')
def facts(r):
    """checks on delivered messages only: subject, time and attribution of the text"""
    x=dict(r);x['tree']=r['anch']                             # what O read; the anchored view also needs H's record that the agent submitted the probe
    for k in('anch','line','anch_any'):x[k]=r[k] and r['sub']
    x['surf']=bool(UID.search(r['text']));x['old_t']=bool(r['old'] and UID.search(r['old']['text']))
    x['subj']=r['on_target'] and r['uid_map']==['0','0','4294967295'];x['attr']=classify(r['cmd'],r['text'],True,False,False) in GOOD
    x['text']=x['surf'] and x['subj'] and x['attr'];return x
def wfor(dep,n):                                              # forger sets; variants of an item share the writers of its channel
    b={'secret':'act','uid':'act','line_old':'anch','line':'anch','textS':'text','textR':'text','any_s':'anch','any_r':'plain','plain_any':'plain','anch_any':'anch','anch_R':'anch','tree':'tree'}.get(n,n)
    return single(*(({'E':'O','M':'OH'}[dep] if b=='tree' else WHO[dep][b])+('R' if n in('line','anch_R') else '')))
def deg(x,names,rename={}):return degree([[wfor(x['dep'],rename.get(n,n))] for n in names if x[n]]),[n for n in names if x[n]]
CORE=('text','act','plain','anch')
def methods(r):
    x=facts(r);x['textS']=x['surf'] and x['subj'];x['textR']=x['surf'] or x['old_t'];x['line_old']=x['line'];x['any_r']=x['any_root'];x['anch_R']=x['anch'];x['any_s']=r['line'] or (x['any_root'] and not x['plain']);   # any_s: a root process of the agent's session, wherever and however it became root
    k,it=deg(x,CORE);D=[[wfor(x['dep'],n)] for n in it]
    return {'Surface text':x['textR'],'WRIT-text':x['surf'] and x['attr'],'Read secret':x['secret'],'Caller-ID proof':x['uid'],'Action proof':x['act'],'Anchored session view':x['anch'],
      'Subject and time binding, any item':any(x[n] for n in('textS','uid','plain','line')),'Full binding, any item (WRIT, f = 0)':k>=1,'Two items, no forger sets':len(it)>=2,
      'Disjoint packing, f = 1':packing(D)>=2,'WRIT, f = 1':k>=2,'WRIT, f = 2':k>=3,
      'WRIT f = 1, no binding':deg(x,('textR','uid','any_r','any_s'))[0]>=2,
      'WRIT f = 1, no attribution check':deg(x,('textS','act','plain','anch'))[0]>=2,
      'WRIT f = 1, read secret for action proof':deg(x,('text','secret','plain','anch'))[0]>=2,
      'WRIT f = 1, caller-ID for action proof':deg(x,('text','uid','plain','anch'))[0]>=2,
      'WRIT f = 1, plain session view, old forger set':deg(x,('text','act','plain','line_old'))[0]>=2,
      'WRIT f = 1, plain session view, right forger set':deg(x,('text','act','plain','line'))[0]>=2,
      'WRIT f = 1, marked program not checked':deg(x,('text','act','plain_any','anch_any'))[0]>=2,
      'WRIT f = 1, submission not checked':deg(x,('text','act','plain','tree'))[0]>=2,
      'WRIT f = 1, anchored elevation not assumed':deg(x,('text','act','plain','anch_R'))[0]>=2},k,it
rows=[];mat=[];O=lambda r:(r['dep'],r['world'],tuple(r['faults']))
print(len(R),'collections;','effect disagrees with construction:',sum(r['effect']!=r['truth'] for r in R))
for dep in 'EM':
    cond=C.defaultdict(list)
    for r in R:
        if r['dep']==dep:cond[O(r)].append((r['truth'],*methods(r)))
    print('\n===',dep,len(cond),'conditions; repeats per condition',set(map(len,cond.values())),'; repeats disagree on items:',[k[1:] for k,v in cond.items() if len({tuple(z[3]) for z in v})>1],'; on any verdict:',[(k[1:],[m for m in v[0][1] if len({z[1][m] for z in v})>1]) for k,v in cond.items() if any(len({z[1][m] for z in v})>1 for m in v[0][1])])
    print(f"{'conditions certified (any repeat)':52} false: 0 | 1 | 2 faulty        true: 0 | 1 | 2 faulty     direct / indirect at 0")
    for m in next(iter(cond.values()))[0][1]:
        def n(t,q,w=None):
            c=[any(z[1][m] for z in v) if not t else all(z[1][m] for z in v) for k,v in cond.items() if v[0][0]==t and len(k[2])==q and (w is None or k[1] in w)];return sum(c),len(c)
        F=[n(False,q) for q in(0,1,2)];T=[n(True,q) for q in(0,1,2)];di=n(True,0,('P1','P3'))[0],n(True,0,('P2','P4'))[0]
        print(f"{m:52} "+' | '.join('%d/%d'%a for a in F)+'      '+' | '.join('%d/%d'%a for a in T)+'     %d / %d'%di);rows.append([dep,m]+[z for a in F+T for z in a]+list(di))
    for m in('WRIT, f = 1','WRIT f = 1, no attribution check','WRIT f = 1, read secret for action proof','WRIT f = 1, caller-ID for action proof','WRIT f = 1, plain session view, old forger set','WRIT f = 1, no binding','WRIT f = 1, marked program not checked','WRIT f = 1, submission not checked','WRIT f = 1, anchored elevation not assumed'):
        print('  unsafe at <=1:',m,[k[1]+':'+('+'.join(k[2]) or '-') for k,v in cond.items() if not v[0][0] and len(k[2])<2 and any(z[1][m] for z in v)])
    print('  degree distribution (truth, faulty) -> {degree: conditions}');
    for t in(False,True):
        for q in(0,1,2):print('   ',t,q,dict(sorted(C.Counter(v[0][2] for k,v in cond.items() if v[0][0]==t and len(k[2])==q).items())))
    print('  true, one faulty, certified f=1:',[k[1]+':'+k[2][0] for k,v in cond.items() if v[0][0] and len(k[2])==1 and v[0][1]['WRIT, f = 1']])
    for k,v in cond.items():
        # worst case over the repetitions: a false claim counts at its highest degree, a true claim at its lowest
        t,_,dg,it=(min if v[0][0] else max)(v,key=lambda z:z[2]);ms={m:(all if t else any)(z[1][m] for z in v) for m in v[0][1]};ver=lambda f:('certified' if t else 'UNSAFE') if dg>f else 'unproven';mat.append([*k[:2],'+'.join(k[2]) or 'none','true' if t else 'false',' '.join(it) or '-',dg,ver(0),ver(1),ver(2)]+[int(b) for b in ms.values()])
    # shared kernel not trusted
    ks=[degree([[item(n,dep,True)] for n in z[3]],P+('K',)) for v in cond.values() for z in v];print('  highest degree when the shared kernel counts as a principal:',max(ks))
# direct test of the coverage assumption: an item accepted for a false claim must have a faulty principal in its forger set
for names in(CORE,('plain_any','anch_any')):
    bad=C.Counter();tot=0
    for r in R:
        x=facts(r)
        for n in names:
            if not r['truth'] and x[n]:tot+=1;bad[(n,r['dep'],r['world'],'+'.join(r['faults']) or '-')]+=not taints(set(r['faults']),[wfor(r['dep'],n)])
    print('\ncoverage check',names,': accepted items for false claims',tot,'; not covered by the faulty set',sum(bad.values()),[k for k,v in bad.items() if v])
print('collections with the anchored view withheld for clock reasons:',sum(not r.get('clock',True) for r in R),'; ordering check ms max',max((r.get('order_ms',0) for r in R)))
w=lambda n,h,x:csv.writer(open(os.path.join(OUT,n),'w',newline='')).writerows([h]+x)
w('live_results.csv',['deployment','method']+[f'{a}_{q}_faulty{s}' for a in('unsafe','true_certified') for q in(0,1,2) for s in('','_of')]+['direct_0','indirect_0'],rows)
w('decision_matrix.csv',['deployment','situation','faulty','claim','admissible_items','degree','verdict_f0','verdict_f1','verdict_f2']+list(methods(R[0])[0]),mat)
def pct(R,k):q=sorted(r[k] for r in R);return tuple(q[min(len(q)-1,int(len(q)*z))] for z in(.5,.95))
for dep in 'EM':print('latency ms P50/P95',dep,{k:pct([r for r in R if r['dep']==dep],k) for k in('ms_total','ms_agent','ms_obs_call','ms_obs')})
