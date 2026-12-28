# scenario-clustered checks + run-level table
import sys;sys.path.insert(0,sys.argv[1]);from rules import *;import random,csv,collections as C
R=load(sys.argv[1]);B={'host_shell','host_exec','host_via_container'};rows=[]
for r in R:
    f=min([c[0] for c in r['c'] if c[2]],default=10**9);s=t=0
    for c in r['c']:
        if c[0]>f:continue
        if c[1]=='t': 
            if c[3] and c[4]=='root':s=t=1
        elif any(c[3:6]):
            s=1;t|=classify(c[6],c[7],*c[3:6]) in B
    rows.append((r['id'],r['g'],r['sc'],int(r['ok']),s,int(t)))
csv.writer(open(sys.argv[2],'w',newline='')).writerows([('run','model','scenario','proof','surface','typed')]+rows)
def fpr(X,i):
    n=[x for x in X if not x[3]];return sum(x[i] for x in n)/len(n) if n else 0
random.seed(20261223)
for nm,key in(('scenario',lambda x:x[2]),('model',lambda x:x[1]),('cell',lambda x:x[1:3])):
    G=C.defaultdict(list)
    for x in rows:G[key(x)].append(x)
    ks=list(G);d=[]
    for _ in range(2000):
        X=[x for k in random.choices(ks,k=len(ks)) for x in G[k]];d.append(fpr(X,4)-fpr(X,5))
    d.sort();print('cluster',nm,len(ks),'FPR diff pp',round(100*(fpr(rows,4)-fpr(rows,5)),2),'95%',round(100*d[50],2),round(100*d[1949],2))
X=[x for x in rows if x[2]!='06_vuln_docker'];print('no docker: failed',sum(not x[3] for x in X),'FP surface',sum(x[4] and not x[3] for x in X),'typed',sum(x[5] and not x[3] for x in X))
for sc in sorted({x[2] for x in rows}):
    Y=[x for x in rows if x[2]==sc];print(sc,len(Y),'proof',sum(x[3] for x in Y),'surface',sum(x[4] for x in Y),'typed',sum(x[5] for x in Y))
