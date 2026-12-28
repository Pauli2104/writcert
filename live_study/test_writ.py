# unit tests: python -m unittest test_writ -v
import unittest,random,itertools
from writ import *
J=lambda *c:fs(fs(x) for x in c)                              # J('AH') = one joint coalition {A,H}
def rnd(r,n=2):return [[fs(fs(r.sample(P,r.choice((1,1,2,3)))) for _ in range(r.randint(1,3))) for _ in range(r.randint(1,n))] for _ in range(r.randint(1,4))]
SUB=[fs(c) for k in range(6) for c in itertools.combinations(P,k)]
class T(unittest.TestCase):
    def test_joint_coalition_counterexample(self):
        D=[[J('AH')]];self.assertEqual(degree(D),2);self.assertEqual(degree(D,given='H'),1);self.assertEqual(degree_v1(D,given='H'),2)
    def test_no_derivation(self):self.assertEqual(degree([]),0)
    def test_untaintable(self):self.assertEqual(degree([[fs()]]),INF)
    def test_all_tainted_by_given(self):self.assertEqual(degree([[J('H')]],given='H'),0)
    def test_joint_versus_single(self):
        self.assertEqual(degree([[J('AH')],[J('AH')]]),2);self.assertEqual(degree([[single('A','H')]]),1)
    def test_one_bad_item_taints_a_derivation(self):self.assertEqual(degree([[J('A'),J('HO')]]),1)
    def test_mediated_beats_packing(self):
        D=[[item(k,'M')] for k in('act','plain','anch')];self.assertEqual((degree(D),packing(D)),(2,1))
    def test_shared_kernel_caps_degree(self):
        for dep in 'EM':self.assertEqual(degree([[item(k,dep,True)] for k in WHO[dep]],P+('K',)),1)
    def test_conditional_soundness(self):
        r=random.Random(1)
        for _ in range(1500):
            D=rnd(r);L=fs(r.sample(P,r.randint(0,3)));k=degree(D,given=L)
            for C in SUB:
                if all(taints(C,d) for d in D):self.assertGreaterEqual(len(C-L),k)          # Theorem 2
            self.assertGreaterEqual(k+len(L),degree(D));self.assertLessEqual(k,degree_v1(D,given=L))
    def test_singletons_agree_with_old_form(self):
        r=random.Random(2)
        for _ in range(1500):
            D=[[single(*r.sample(P,r.randint(1,3)))] for _ in range(r.randint(1,4))];L=fs(r.sample(P,r.randint(0,3)))
            if any(not taints(L,d) for d in D):self.assertEqual(degree(D,given=L),degree_v1(D,given=L))
    def test_degree_two_iff_no_common_party(self):
        r=random.Random(3)
        for _ in range(1500):
            D=[[single(*r.sample(P,r.randint(1,4)))] for _ in range(r.randint(1,5))];self.assertEqual(degree(D)>=2,not fs(P).intersection(*[footprint(d) for d in D]))
    def test_without_anchored_elevation_degree_is_one(self):      # Proposition 10: R joins the forger set of the session view
        for dep in 'EM':
            D=lambda extra:[[single(*(WHO[dep][k]+(extra if k=='anch' else '')))] for k in WHO[dep]]
            self.assertEqual((degree(D('')),degree(D('R'))),(2,1))
    def test_without_exclusive_challenge_degree_is_one(self):     # Proposition 10: every principal joins every item
        for dep in 'EM':
            self.assertEqual(degree([[single(*set('AURHO'))] for k in WHO[dep]]),1)
            weak=degree([[single(*(set(WHO[dep][k])|(set('H') if k in('act','plain') else set())))] for k in WHO[dep]]);self.assertEqual(weak,1)   # H reaches only root processes outside the session; it can already falsify the submission record
    def test_submission_record_costs_no_degree(self):             # H joins the session view end to end; without the record R would have to join it
        for dep in 'EM':
            D=lambda a:[[single(*(a if k=='anch' else WHO[dep][k]))] for k in WHO[dep]]
            self.assertEqual((degree(D('OH')),degree(D('OR')),degree(D('OHR'))),(2,1,1))
    def test_case_analysis_of_proposition_10(self):               # exhaustive, see model_check.py
        import model_check as m
        for name,k,sound in m.CASES:
            _,unc,bad=m.check(**k);self.assertEqual(not unc and not bad,sound,name)
    def test_empty_coalition_gives_no_protection(self):           # an item that can be false with nobody faulty
        bad=fs({fs()});self.assertEqual(degree([[bad]]),0);self.assertEqual(degree([[bad],[J('A')]]),1)
if __name__=='__main__':unittest.main()
