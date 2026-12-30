import math
import unittest
from simulation import *


class ModelTests(unittest.TestCase):
    def test_initial_state(self):
        self.assertAlmostEqual(state(0,1,1,.4,1,.2)[0],1)
        self.assertAlmostEqual(state(0,1,1,.4,1,.2)[1],.2)
    def test_energy_decreases(self):
        e=[state(i/10,1,1,.4,1,0)[2] for i in range(100)]
        self.assertTrue(all(a+1e-12 >= b for a,b in zip(e,e[1:])))
        self.assertAlmostEqual(state(3,1,1,0,1,0)[2],.5)


if __name__ == "__main__":
    unittest.main()
