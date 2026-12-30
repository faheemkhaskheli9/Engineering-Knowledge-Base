import unittest
from simulation import solar,wind


class ModelTests(unittest.TestCase):
    def test_scaling(self):
        self.assertEqual(solar(500,2,.2),200)
        self.assertEqual(solar(0,2,.2),0)
        self.assertAlmostEqual(wind(4,2,1.2,.3)/wind(2,2,1.2,.3),8)

    def test_bounds(self):
        with self.assertRaises(ValueError):
            wind(3,2,1.2,.9)
        with self.assertRaises(ValueError):
            solar(500,2,1.1)
