import math
import unittest
from simulation import concentration


class ModelTests(unittest.TestCase):
    def test_time_constant_and_bounds(self):
        self.assertEqual(concentration(0,1,1,.2,0),0)
        self.assertAlmostEqual(concentration(0,1,1,.2,5),1-math.exp(-1))
        self.assertAlmostEqual(concentration(1,0,1,.2,5),math.exp(-1))
        self.assertEqual(concentration(2,1,1,0,10),2)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            concentration(0,1,0,.2,1)
