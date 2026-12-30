import math
import unittest
from simulation import *


class ModelTests(unittest.TestCase):
    def test_boundary_and_midspan(self):
        self.assertEqual(deflection(0,2,1,100),0)
        self.assertEqual(deflection(2,2,1,100),0)
        self.assertAlmostEqual(deflection(1,2,1,100),1/600)
    def test_symmetry_and_scaling(self):
        self.assertAlmostEqual(deflection(.3,2,1,100),deflection(1.7,2,1,100))
        self.assertAlmostEqual(deflection(.3,2,2,100),2*deflection(.3,2,1,100))


if __name__ == "__main__":
    unittest.main()
