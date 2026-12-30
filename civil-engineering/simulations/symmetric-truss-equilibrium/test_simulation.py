import math
import unittest
from simulation import forces


class ModelTests(unittest.TestCase):
    def test_equilibrium(self):
        theta=math.pi/4
        upper,tie,reaction=forces(1,theta)
        self.assertAlmostEqual(-2*upper*math.sin(theta),1)
        self.assertAlmostEqual(tie+upper*math.cos(theta),0)
        self.assertAlmostEqual(2*reaction,1)
    def test_zero_and_domain(self):
        self.assertEqual(forces(0,math.pi/4),(0,0,0))
        with self.assertRaises(ValueError):
            forces(1,0)


if __name__ == "__main__":
    unittest.main()
