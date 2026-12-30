import math
import unittest
from simulation import forward, inverse


class KinematicsTests(unittest.TestCase):
    def test_round_trip_both_branches(self):
        for lengths, point in [((1, 1), (1, 1)), ((2, 1), (2, .5)), ((1, 1), (-1, .5))]:
            solutions = inverse(*lengths, *point)
            self.assertEqual(len(solutions), 2)
            for q in solutions:
                self.assertLess(math.dist(forward(*lengths, *q), point), 1e-10)

    def test_singular_and_unreachable(self):
        self.assertEqual(len(inverse(1, 1, 2, 0)), 1)
        self.assertLess(math.dist(forward(1, 1, *inverse(1, 1, 0, 0)[0]), (0, 0)), 1e-10)
        for args in [(1, 1, 3, 0), (2, 1, 0, 0), (0, 1, 1, 1)]:
            with self.assertRaises(ValueError):
                inverse(*args)
