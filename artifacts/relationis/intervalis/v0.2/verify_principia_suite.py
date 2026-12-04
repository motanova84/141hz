import unittest
from rational_verifier import I,C,F,point,linear_certificate,root_certificate
from verify_prony_witness import verify,around

class CertificationTests(unittest.TestCase):
    def test_interval_product(self):
        self.assertEqual(I(-2,3)*I(-4,5),I(-12,15))
    def test_linear(self):
        self.assertEqual(linear_certificate([[point(2)]],[point(4)],[[point(F(1,2))]],[point(2)]),(0,0))
    def test_singular(self):
        self.assertIsNone(linear_certificate([[point()]],[point(1)],[[point(1)]],[point()]))
    def test_root(self):
        self.assertTrue(root_certificate([point(-1),point(1)],around(point(1),F(1,10)),point(1),point(1)))
    def test_wrong_root(self):
        self.assertFalse(root_certificate([point(-1),point(1)],around(point(2),F(1,10)),point(2),point(1)))
    def test_touching(self):
        self.assertFalse(around(point(),F(1,2)).disjoint(around(point(1),F(1,2))))
    def test_invalid_input(self):
        with self.assertRaises(ValueError): verify({"samples":[]})

if __name__=="__main__":
    unittest.main(verbosity=2)
