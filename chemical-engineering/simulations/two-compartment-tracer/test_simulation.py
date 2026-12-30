import math
import unittest
from simulation import response


class ModelTests(unittest.TestCase):
    def test_initial_and_known(self):
        self.assertEqual(response(0),(0,0))
        self.assertAlmostEqual(response(1)[1],1-2/math.e)
    def test_lag_and_equilibrium(self):
        for t in range(20):
            a,b=response(t)
            self.assertTrue(0 <= b <= a <= 1)
        self.assertAlmostEqual(response(100)[1],1)


if __name__ == "__main__":
    unittest.main()
