# random check of the corrected conditional degree (Eq. 4), Theorem 2 and Corollary 4. usage: python formal_check2.py SEED CASES
import sys,random,itertools,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','live_study'))
from writ import *
r=random.Random(int(sys.argv[1]));T=int(sys.argv[2]);v=c=over=0;unsafe=0
SUB=[fs(x) for k in range(6) for x in itertools.combinations(P,k)]
for _ in range(T):
    D=[[fs(fs(r.sample(P,r.choice((1,1,2,3)))) for _ in range(r.randint(1,3))) for _ in range(r.randint(1,2))] for _ in range(r.randint(1,4))];L=fs(r.sample(P,r.randint(1,2)))
    k=degree(D,given=L);o=degree_v1(D,given=L);bad=[C for C in SUB if all(taints(C,d) for d in D)]
    v+=any(len(C-L)<k for C in bad);c+=o<k;over+=o>k
    unsafe+=any(len(C-L)<o for C in bad)                          # the old value promises safety against this many extra faults, and is wrong
print('cases',T,'| Theorem 2 violated',v,'| old below new',c,'| old above new',over,'| old value gives a false guarantee',unsafe)
