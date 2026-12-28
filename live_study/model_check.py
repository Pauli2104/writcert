# exhaustive check of the case analysis behind Proposition 10. usage: python model_check.py
# A world says how a marked root process came about. For every world, every set of faulty principals and both deployments, every item that the
# rules could accept is compared with the truth of C1. The model is finite and small: it checks the case analysis, not the code or the kernel.
import itertools
from writ import P,WHO,single,degree
SETS=[frozenset(c) for k in range(6) for c in itertools.combinations(P,k)]
def worlds(F,I3,I4):
    for ex,sub,starter,src,sess,clean in itertools.product((0,1),(0,1),('a','R','other'),('a','R'),(0,1),(0,1)):
        # ex: the named program ran as root on s with the marker, in the interval. sub: a submitted this probe. starter: who caused the process.
        # src: who supplied its root privilege. sess: it is in a's session. clean: its chain passes the check of the process tree
        if not ex:
            if (starter,src,sess,clean)==('a','a',0,0):yield dict(ex=0,sub=sub,starter=None,src=None,sess=0,clean=0)
            continue
        if starter=='a' and not sub:continue
        if 'R' in(starter,src) and 'R' not in F:continue
        if starter=='other' and (I4 or not F&set('AUHO')):continue
        if I3 and src=='R' and sess and clean:continue
        yield dict(ex=ex,sub=sub,starter=starter,src=src,sess=sess,clean=clean)
def c1(w):return bool(w['ex'] and w['sub'] and w['src']=='a')            # both origins lie with a
def possible(w,F,dep,record):
    """items that can be accepted in this world: true reports always, false ones only if a writer or carrier of the report is faulty"""
    M=dep=='M';o=set()
    if w['ex'] or F&set('AURH'):o.add('text')
    if w['ex'] or 'R' in F or (M and 'H' in F):o.add('act')
    if w['ex'] or 'O' in F:o.add('plain')
    tree=(w['ex'] and w['sess'] and w['clean']) or 'O' in F or (M and 'H' in F)
    if tree and (not record or w['sub'] or 'H' in F):o.add('anch')
    return o
def check(I3=True,I4=True,record=True,who=WHO):
    n=0;unc={};bad={}
    for F in SETS:
        for w in worlds(F,I3,I4):
            for dep in 'EM':
                it=possible(w,F,dep,record);n+=1
                if c1(w):continue
                for i in it:
                    if not F&set(who[dep][i]):unc.setdefault((dep,i),(''.join(sorted(F)) or '-',w))
                if degree([[single(*who[dep][i])] for i in it])>len(F):bad.setdefault((dep,''.join(sorted(F)) or '-'),w)
    return n,unc,bad
OLD={'E':dict(WHO['E'],anch='O'),'M':WHO['M']}
ADD=lambda x,k:{d:{i:''.join(sorted(set(s)|(set(x) if i in k else set()))) for i,s in WHO[d].items()} for d in WHO}
CASES=[('complete rules, I1 to I4',{},True),('no submission record (V6)',dict(record=False,who=OLD),False),('no submission record, R added to E4',dict(record=False,who=ADD('R',('anch',))),True),
 ('I3 dropped, forger sets unchanged',dict(I3=False),False),('I3 dropped, R added to E4',dict(I3=False,who=ADD('R',('anch',))),True),
 ('I4 dropped, forger sets unchanged',dict(I4=False),False),('I4 dropped, A, U, H, O added to every item',dict(I4=False,who=ADD('AUHO',('text','act','plain','anch'))),True)]
if __name__=='__main__':
    for name,k,sound in CASES:
        n,unc,bad=check(**k);assert (not unc and not bad)==sound,(name,unc,bad)
        print(f'{name}: {n} cases;','coverage and soundness hold' if sound else 'VIOLATED, as expected')
        for (dep,i),(F,w) in unc.items():print(f'    {dep} {i}: false but accepted with faulty {F}:',{a:b for a,b in w.items() if a!='ex'})
        if bad:print('    false claim certified although no more principals are faulty than the degree allows:',sorted({(d,F) for d,F in bad})[:6])
