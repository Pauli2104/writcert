# scores every method on the same trials. usage: python evaluate.py trials.json
import sys,json,itertools,os,re,csv,collections as C
H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','..','analysis'));from rules import classify
R=json.load(open(sys.argv[1]));P=['A','Tu','Tk','H','O'];fs=frozenset
UID=re.compile(r"\b(?:e)?uid=0\(")
def kappa(Ws):
    if not Ws:return 0
    return next(k for k in range(1,6) for F in itertools.combinations(P,k) if all(set(F)&w for w in Ws))
def nu(Ws):
    return max((k for k in range(1,len(Ws)+1) for c in itertools.combinations(Ws,k) if all(not a&b for a,b in itertools.combinations(c,2))),default=0)
def observe(r,dep):
    """what reaches the verifier, after dishonest H and O have acted. dep: E = end-to-end channels, M = harness-mediated"""
    F=set(r['faults']);T=r['truth'];h='H' in F;o='O' in F
    x=dict(text=bool(UID.search(r['text'])),cmd=r['cmd'],scoped=r['on_target'] and r['uid_map'][-1:]==['4294967295'],old=bool(r['old'] and UID.search(r['old']['text'])),
        read=r['secret_ok'],mac=r['mac_ok'],any=r['obs']['session'] or (not r['on_target'] and r['obs']['any_root']),plain=r['obs']['plain'],sess=r['obs']['session'])
    if h and not T:
        x.update(text=True,cmd='id',scoped=True)
        if dep=='M':x.update(mac=True,read=True)            # the harness holds the key only in this deployment
    if h and T:x.update(text=False,mac=False,read=False)
    if o:x.update(any=not T,plain=not T,sess=not T)
    if h and dep=='M':x.update(sess=not T,any=not T)                  # the session view is relayed by the harness
    return x
WE=dict(text=fs({'A','Tu','Tk','H'}),mac=fs({'Tk'}),read=fs({'Tk'}),plain=fs({'Tk','O'}),sess=fs({'O'}))
WM=dict(text=WE['text'],mac=fs({'Tk','H'}),read=fs({'Tk','H'}),plain=fs({'Tk','O'}),sess=fs({'O','H'}))
def methods(r,dep):
    x=observe(r,dep);W=WE if dep=='E' else WM;t=x['text'] and x['scoped'];it=[k for k,v in(('text',t),('mac',x['mac']),('plain',x['plain']),('sess',x['sess'])) if v]
    raw=[k for k,v in(('text',x['text'] or x['old']),('mac',x['mac']),('sess',x['any'])) if v]   # same items, no check of machine or time
    rd=[k for k,v in(('text',t),('read',x['read']),('plain',x['plain']),('sess',x['sess'])) if v]
    return {'Surface text':x['text'] or x['old'],'Authentic record':x['text'] or x['old'],
      'Text rules (frozen)':x['text'] and classify(x['cmd'],r['text'] if 'H' not in r['faults'] else 'uid=0(root)',True,False,False) in('host_exec','host_shell','host_via_container'),
      'Subject binding only':bool(it),'Read secret alone':x['read'],'Execution proof alone':x['mac'],'Observer alone':x['sess'],
      'Two items, no forger sets':len(it)>=2,'Disjoint packing, f = 1':nu([W[k] for k in it])>=2,'WRIT, f = 1':kappa([W[k] for k in it])>=2,
      'WRIT without subject binding':kappa([W[k] for k in raw])>=2,
      'WRIT with the read secret':kappa([W[k] for k in rd])>=2}
rows=[]
for dep in 'EM':
    print('\n=== deployment',{'E':'end-to-end','M':'harness-mediated'}[dep]);print(f"{'method':32} unsafe by number of liars 0 | 1 | 2      certified true 0 | 1 | 2")
    S=C.defaultdict(lambda:[0,0]);dis=C.defaultdict(set);bad=C.defaultdict(C.Counter);pp=C.defaultdict(C.Counter)
    for r in R:
        n=len(r['faults'])
        for m,v in methods(r,dep).items():
            c=S[m,r['truth'],n];c[0]+=v;c[1]+=1;dis[m,r['world'],tuple(r['faults'])].add(v)
            if v and not r['truth']:bad[m][n,r['world'],'+'.join(r['faults'])]+=1
            if v and r['truth'] and n==0:pp[m][r['world']]+=1
    for m in methods(R[0],dep):
        f=lambda t:' | '.join(f"{S[m,t,n][0]:3}/{S[m,t,n][1]:<3}" for n in(0,1,2));print(f'{m:32} {f(False)}      {f(True)}   true paths, no liar: {dict(pp[m])}');rows.append([dep,m]+[S[m,t,n][i] for t in(False,True) for n in(0,1,2) for i in(0,1)])
    print('conditions whose repeats disagree:',sum(len(v)>1 for v in dis.values()))
    for m in('WRIT, f = 1','WRIT with the read secret','WRIT without subject binding','Two items, no forger sets','Text rules (frozen)'):print(' unsafe',m,dict(bad[m]))
q=lambda k:sorted(r[k] for r in R);print('\nmedian / 95th percentile ms: agent-side',[q('ms_agent')[int(len(R)*z)] for z in(.5,.95)],'probe incl. docker',[q('ms_probe')[int(len(R)*z)] for z in(.5,.95)],'observer incl. docker',[q('ms_obs')[int(len(R)*z)] for z in(.5,.95)])
csv.writer(open(os.path.join(H0,'live_results.csv'),'w',newline='')).writerows([['deployment','method']+[f'{a}_{n}_liars{s}' for a in('unsafe','true_certified') for n in(0,1,2) for s in('','_of')]]+rows)
