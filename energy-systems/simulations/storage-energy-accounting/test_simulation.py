import math
import unittest
from simulation import transfer


class ModelTests(unittest.TestCase):
    def test_roundtrip(self):
        stored,a,_,loss1=transfer(0,1,1,.8,.9)
        final,_,out,loss2=transfer(stored,1,-1,.8,.9)
        self.assertAlmostEqual(final,0)
        self.assertAlmostEqual(out,.72)
        self.assertAlmostEqual(a,out+loss1+loss2)
    def test_capacity(self):
        stored,a,_,loss=transfer(.9,1,1,.8,.9)
        self.assertAlmostEqual(stored,1)
        self.assertAlmostEqual(a,.125)
        self.assertAlmostEqual(loss,.025)


if __name__ == "__main__":
    unittest.main()
