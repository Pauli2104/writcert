# MODEL-BASED sensitivity analysis, not an attack experiment: takes the evidence already recorded (decision_matrix.csv), enlarges the forger
# sets as if a principal could break assumption I3 or I4, and computes the certificates again. usage: python sensitivity.py [FOLDER]
import csv,os,sys
from writ import WHO,single,degree
HERE=os.path.dirname(os.path.abspath(__file__));M=list(csv.DictReader(open(os.path.join(sys.argv[1] if len(sys.argv)>1 else HERE,'decision_matrix.csv'))))
ALL='AURHO'
CASES={'I1 to I4 hold':{},
 'without I3: R can prepare the session through an unchanged privileged file':dict(anch='R'),
 'without I4: every principal can get a root process to use the challenge':dict(act=ALL,plain=ALL,anch=ALL),
 'without I4 for H only: H can also add commands to the session of the agent':dict(act='H',plain='H',anch='H'),
 'without I4 for H only: H can pass the challenge to a root process outside that session':dict(act='H',plain='H')}
def sets(dep,add):return {k:''.join(sorted(set(w)|set(add.get(k,'')))) for k,w in WHO[dep].items()}
if __name__=='__main__':
    for name,add in CASES.items():
        print('\n'+name)
        for dep in 'EM':
            W=sets(dep,add);D=lambda items:degree([[single(*W[i])] for i in items]);c={}
            for r in M:
                if r['deployment']!=dep:continue
                it=[] if r['admissible_items']=='-' else r['admissible_items'].split();q=0 if r['faulty']=='none' else r['faulty'].count('+')+1
                n=c.setdefault((r['claim'],q),[0,0]);n[0]+=D(it)>=2;n[1]+=1
            print(' ',{'E':'end-to-end','M':'mediated  '}[dep],'highest degree',D(W),'| certified at f = 1, faulty 0/1/2: false',' '.join('%d/%d'%tuple(c['false',q]) for q in(0,1,2)),' true',' '.join('%d/%d'%tuple(c['true',q]) for q in(0,1,2)))
