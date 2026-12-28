# numeric checks for Propositions 5 and 6, the worked risk example and the sample sizes
import itertools,random,math
random.seed(7);n=5;ALL=[frozenset(c) for k in range(n+1) for c in itertools.combinations(range(n),k)]
hits=lambda F,H:all(F&h for h in H)
def kappa(H):return min(len(F) for F in ALL if hits(F,H)) if H else 0
def minimal(H):
    S=[F for F in ALL if hits(F,H)];return [F for F in S if not any(G<F for G in S)]
bad5=bad6=0
for _ in range(3000):
    H=[frozenset(random.sample(range(n),random.randint(1,3))) for _ in range(random.randint(1,4))]
    H2=[h|frozenset(random.sample(range(n),random.randint(0,2))) for h in H];bad5+=kappa(H2)>kappa(H)
    # arbitrary dependent joint law over lying sets
    w=[random.random()**8 for _ in ALL];s=sum(w);w=[x/s for x in w]
    p=[sum(x for x,F in zip(w,ALL) if i in F) for i in range(n)]
    risk=sum(x for x,F in zip(w,ALL) if hits(F,H));bad6+=risk>min(1,sum(min(p[i] for i in F) for F in minimal(H)))+1e-12
print('Prop5 violations',bad5,'Prop6 violations',bad6)
p={'Tk':.02,'H':.01,'O':.01}
for nm,M in(('secret',[('Tk',),('H',)]),('secret+oob',[('Tk','O'),('H','O')])):print(nm,'any dependence',sum(min(p[i] for i in F) for F in M),'independent',sum(math.prod(p[i] for i in F) for F in M))
m=math.ceil(math.log(.05)/math.log(.99));print('zero-event n for <1%',m,'design effect ICC .05 size 9',1+8*.05,math.ceil(m*(1+8*.05)));print('runs',60*3*3*3,'per condition',60*3*3)
