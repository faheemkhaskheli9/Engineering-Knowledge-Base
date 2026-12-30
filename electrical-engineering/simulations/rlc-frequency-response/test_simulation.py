import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_resonance(self):
        self.assertAlmostEqual(impedance(2,4,.25,1),2)
        self.assertGreater(impedance(2,4,.25,2),2)
    def test_invalid_frequency(self):
        with self.assertRaises(ValueError):
            impedance(1,1,1,0)


if __name__ == "__main__":
    unittest.main()
