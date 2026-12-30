import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_quadratic_scaling(self):
        a,b = forces(1,1,1,.5,.1)
        c,d = forces(2,1,1,.5,.1)
        self.assertAlmostEqual(c,4*a)
        self.assertAlmostEqual(d,4*b)
    def test_zero_and_invalid_drag(self):
        self.assertEqual(forces(0,1,1,.5,.1),(0,0))
        with self.assertRaises(ValueError):
            forces(1,1,1,.5,-.1)


if __name__ == "__main__":
    unittest.main()
