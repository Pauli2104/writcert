# WRIT core: forging coalitions, certification degree, conditional degree. Used by the live study, the formal check and the unit tests.
import itertools
INF=float('inf')
P=('A','U','R','H','O')            # agent, target unprivileged, target privileged userspace, harness, observer
fs=frozenset
def single(*w):return fs(fs({x}) for x in w)                       # forger set {a,b} = coalitions {a},{b}
def taints(C,D):return any(F<=C for e in D for F in e)             # D: derivation = list of items; an item = family of forging coalitions
def degree(Ds,principals=P,given=()):
    """smallest number of ADDITIONAL faulty principals that, together with `given`, taint every derivation (Eq. 4)"""
    L=fs(given);rest=[p for p in principals if p not in L]
    if not Ds:return 0
    return next((k for k in range(len(rest)+1) for C in itertools.combinations(rest,k) if all(taints(L|set(C),D) for D in Ds)),INF)
def degree_v1(Ds,principals=P,given=()):
    """the WRONG earlier version: drop derivations tainted by `given`, then forget `given`"""
    L=fs(given);return degree([D for D in Ds if not taints(L,D)],principals)
def coalitions(Ds,principals=P,given=()):
    k=degree(Ds,principals,given);L=fs(given)
    return [] if k in(0,INF) else [fs(C) for C in itertools.combinations([p for p in principals if p not in L],k) if all(taints(L|set(C),D) for D in Ds)]
def footprint(D):return fs().union(*[F for e in D for F in e])
def packing(Ds):
    W=[footprint(D) for D in Ds];return max((k for k in range(1,len(W)+1) for c in itertools.combinations(W,k) if all(not a&b for a,b in itertools.combinations(c,2))),default=0)
# who can falsify each item. E: end-to-end, M: harness-mediated. K (shared kernel) is added to every item when it is not trusted
WHO={'E':dict(text='AURH',act='R',plain='RO',anch='OH'),'M':dict(text='AURH',act='RH',plain='RO',anch='OH')}   # anch needs two reports: the process tree from O and the submission record from H
def item(name,dep,kernel=False):return single(*(WHO[dep][name]+('K' if kernel else '')))
