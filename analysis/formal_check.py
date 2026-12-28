# numerical checks of the revised theorems: coalitional forging, conservative reduction, risk bounds, adaptive selection
import random,itertools,time,sys,statistics as st
# usage: python formal_check.py [SHARD NSHARDS]   (20,000 cases in total)
SH,NS=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,1);random.seed(20261224+SH)
n=5;ALL=sorted(range(32),key=lambda c:bin(c).count('1'));SZ=[bin(c).count('1') for c in range(32)]
def fam():return [sum(1<<i for i in random.sample(range(n),random.choice((1,1,2,3)))) for _ in range(random.randint(1,3))]   # minimal forging coalitions of one item
def rule(Ds):return [frozenset(F for e in D for F in e) for D in Ds]  # a derivation falls if any forging coalition of any item is inside C
def falls(C,Ds):return all(any(F&C==F for F in D) for D in Ds)
kappa=lambda Ds:next((SZ[C] for C in ALL if falls(C,Ds)),99)
def W(D):
    w=0
    for F in D:w|=F
    return w                                                        # conservative singleton footprint
hits=lambda C,Ws:all(C&w for w in Ws)
hit=lambda Ws:next(SZ[C] for C in ALL if hits(C,Ws))
v=[0]*5;strict=tight=0;T=20000//NS
for _ in range(T):
    Ds=rule([[fam() for _ in range(random.randint(1,2))] for _ in range(random.randint(1,4))]);Ws=[W(D) for D in Ds];k=kappa(Ds);h=hit(Ws)
    v[0]+=h>k;strict+=h<k                                           # conservative reduction never raises the degree
    v[1]+=any(SZ[L]<k and falls(L,Ds) for L in ALL)                 # Theorem 1, every liar set
    S=random.sample(ALL,6);w=[random.random()**3 for _ in S];z=sum(w)*random.choice((1,3,20));w=[x/z for x in w]   # random joint distribution of compromise
    p=[sum(x for s,x in zip(S,w) if s>>i&1) for i in range(n)]
    ex=sum(x for s,x in zip(S,w) if hits(s,Ws));M=[]
    for C in ALL:
        if hits(C,Ws) and not any(B&C==B for B in M):M.append(C)
    b1=sum(min(p[i] for i in range(n) if C>>i&1) for C in M);b2=min(sum(p[i] for i in range(n) if a>>i&1) for a in Ws)
    v[2]+=ex>b1+1e-12;v[3]+=ex>b2+1e-12;tight+=b2<b1-1e-12
    f=random.choice((1,2));pool=[[W(D) for D in rule([[fam()] for _ in range(random.randint(1,4))])] for _ in range(5)];pool=[q for q in pool if hit(q)>f]
    v[4]+=sum(x for s,x in zip(S,w) if any(hits(s,q) for q in pool))>sum(p)/(f+1)+1e-12   # structure picked after seeing the state
print('cases',T,'| conservative degree above exact',v[0],'(strictly below in',strict,') | Theorem 1 violations',v[1],'| union bound broken',v[2],'| derivation bound broken',v[3],'tighter in',tight,'| adaptive bound broken',v[4])
if SH:sys.exit()
def bounds(Ds,p):
    A=list(p);C=[frozenset(c) for k in range(1,len(A)+1) for c in itertools.combinations(A,k)];M=[c for c in C if all(c&d for d in Ds)];M=[c for c in M if not any(b<c for b in M)]
    ind=0
    for s in itertools.product((0,1),repeat=len(A)):
        on={a for a,b in zip(A,s) if b}
        if all(on&d for d in Ds):
            q=1
            for a,b in zip(A,s):q*=p[a] if b else 1-p[a]
            ind+=q
    return dict(degree=min(map(len,M)),union=round(sum(min(p[i] for i in c) for c in M),4),derivation=round(min(sum(p[i] for i in d) for d in Ds),4),independent=round(ind,6))
p=dict(Tk=.02,H=.01,O=.01);F=frozenset
print('execution proof alone',bounds([F({'Tk'})],p));print('proof + session view, end-to-end',bounds([F({'Tk'}),F({'O'})],p));print('three items, harness-mediated',bounds([F({'Tk','H'}),F({'Tk','O'}),F({'H','O'})],p))
# cost of the exact search as the evidence grows (footprints given; building derivations is extra)
print('principals derivations median ms')
for m in(5,10,15):
    for d in(10,100,1000):
        t=[]
        for _ in range(5):
            H=[sum(1<<i for i in random.sample(range(m),min(m,random.randint(2,5)))) for _ in range(d)];a=time.perf_counter()
            B2=[1<<i for i in range(m)];H=set(H);H=[x for x in H if not any(y!=x and y&x==y for y in H)]
            for k in range(1,m+1):
                if any(all(sum(c)&x for x in H) for c in itertools.combinations(B2,k)):break
            t.append(1000*(time.perf_counter()-a))
        print(' ',m,d,round(st.median(t),2))
