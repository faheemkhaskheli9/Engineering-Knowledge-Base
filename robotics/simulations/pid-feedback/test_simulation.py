import unittest
from simulation import response


class ModelTests(unittest.TestCase):
    def test_proportional_and_pi(self):
        self.assertAlmostEqual(list(response(1,0,0))[-1][1], .5, places=6)
        self.assertAlmostEqual(list(response(1,.8,0))[-1][1], 1, places=3)

    def test_no_feedback_and_invalid(self):
        self.assertTrue(all(y==0 for _,y,_ in response(0,0,0,steps=3)))
        with self.assertRaises(ValueError):
            list(response(1,0,0,dt=0))
