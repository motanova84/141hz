import unittest
from fractions import Fraction as F
from extremalis import EDGES, participation, shared_edge, certificate, radius_bound, rational_checks

class TestExtremalis(unittest.TestCase):
    def test_exact_constants(self): self.assertTrue(rational_checks())
    def test_extremizer(self):
        r=participation(shared_edge())
        self.assertEqual(r['N_eff'], F(35,13))
        self.assertEqual(r['p'], (F(3,7),)*2+(F(1,35),)*5)
    def test_cycles(self):
        for m in range(3,8):
            q=dict.fromkeys(EDGES,0)
            for i,j in zip(range(m),list(range(1,m))+[0]):
                q[min(i,j),max(i,j)]+=1 if i<j else -1
            self.assertEqual(participation(q.values())['kappa'],F(7-m,49*m))
    def test_scaling(self): self.assertEqual(participation([-2*x for x in shared_edge()])['kappa'],F(8,245))
    def test_invalid(self):
        for q in ([0]*21,[1]*21,[0]):
            with self.assertRaises(ValueError): participation(q)
    def test_radius(self):
        self.assertTrue(certificate('.18')['guaranteed'])
        self.assertFalse(certificate('.2')['guaranteed'])
        self.assertEqual(radius_bound(0),0)
        with self.assertRaises(ValueError): radius_bound(2)
    def test_monotonic(self):
        b=[radius_bound(F(i,100)) for i in range(101)]
        self.assertTrue(all(x<y for x,y in zip(b,b[1:])))

if __name__=='__main__': unittest.main()
