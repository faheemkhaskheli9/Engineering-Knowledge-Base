import unittest
from simulation import sample


class ModelTests(unittest.TestCase):
    def test_terminal_conditions(self):
        self.assertEqual(sample(0,1,2,0)[:2],(0,0))
        self.assertEqual(sample(0,1,2,2)[:2],(1,0))
        self.assertEqual(sample(0,1,2,1),(.5,.75,0))

    def test_reverse_and_invalid(self):
        self.assertAlmostEqual(sample(1,0,2,1)[1],-.75)
        with self.assertRaises(ValueError):
            sample(0,1,2,3)
