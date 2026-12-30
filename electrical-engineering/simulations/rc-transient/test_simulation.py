import math
import unittest
from simulation import sample


class ModelTests(unittest.TestCase):
    def test_charge_discharge(self):
        self.assertEqual(sample(1000, .001, 1, 0, 0), (0, .001))
        self.assertAlmostEqual(sample(1000, .001, 1, 0, 1)[0], 1 - math.exp(-1))
        self.assertAlmostEqual(sample(1000, .001, 0, 1, 1)[0], math.exp(-1))

    def test_invalid(self):
        for args in [(0, 1, 1, 0, 0), (1, -1, 1, 0, 0), (1, 1, 1, 0, -1)]:
            with self.assertRaises(ValueError):
                sample(*args)
