import math
import unittest
from simulation import step


class ModelTests(unittest.TestCase):
    def test_monotone_and_bounded(self):
        q=0
        for _ in range(100):
            next_q=step(q,1,.1,2,.5,0,1)
            self.assertTrue(q <= next_q <= 1)
            self.assertLessEqual(next_q-q,.05+1e-12)
            q=next_q
        self.assertAlmostEqual(q,1,places=6)
    def test_reject_invalid(self):
        with self.assertRaises(ValueError):
            step(0,1,1,2,.5,0,1)
        with self.assertRaises(ValueError):
            step(0,2,.1,2,.5,0,1)


if __name__ == "__main__":
    unittest.main()
