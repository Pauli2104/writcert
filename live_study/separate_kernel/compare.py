# every decision of the separate-kernel run against the shared-kernel run. usage: python compare.py   (after: python ../evaluate.py trials_vm.json .)
import csv,json,os,collections as C
H=os.path.dirname(os.path.abspath(__file__));rd=lambda p:list(csv.reader(open(os.path.join(H,p),newline='')))
a,b=rd('../decision_matrix.csv'),rd('decision_matrix.csv');h=a[0];assert h==b[0]
A,B=({tuple(r[:3]):r for r in x[1:]} for x in(a,b));print('conditions',len(A),len(B),'same set',A.keys()==B.keys())
n=C.Counter();D=C.defaultdict(list)
for k in sorted(A.keys()&B.keys()):
    for j in range(3,len(h)):
        n[h[j]]+=1
        if A[k][j]!=B[k][j]:D[h[j]].append((':'.join(k),A[k][j],'->',B[k][j]))
print('cells compared',sum(n.values()),'; differing',sum(map(len,D.values())))
for c,v in D.items():print(' ',c,len(v),v[:40])
T=json.load(open(os.path.join(H,'trials_vm.json')));print(len(T),'collections;',len({t['boot_id'] for t in T}),'target kernels; own kernel in all',all(t['own_kernel'] for t in T),'; effect as constructed',sum(t['effect']==t['truth'] for t in T),'; slowest collection s',max(t['ms_total'] for t in T)/1000,'; start-up s min/max',min(t['boot_s'] for t in T),max(t['boot_s'] for t in T))
R=C.defaultdict(set)
for t in T:R[t['dep'],t['world'],'+'.join(t['faults']) or 'none'].add((t['uid'],t['act'],t['plain'],t['line'],t['anch']))
print('conditions whose repetitions disagree on an item:',[':'.join(k) for k,v in R.items() if len(v)>1])
