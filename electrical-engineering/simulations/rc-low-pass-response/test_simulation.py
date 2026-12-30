import math
import unittest
from simulation import response


class ModelTests(unittest.TestCase):
    def test_cutoff(self):
        gain,phase=response(1)
        self.assertAlmostEqual(gain,1/math.sqrt(2))
        self.assertAlmostEqual(phase,-math.pi/4)
    def test_limits(self):
        self.assertEqual(response(0),(1,0))
        self.assertLess(response(100)[0],.01)
        with self.assertRaises(ValueError):
            response(-1)


if __name__ == "__main__":
    unittest.main()
