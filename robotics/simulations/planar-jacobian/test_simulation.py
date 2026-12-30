import math
import unittest
from simulation import jacobian, velocity


class ModelTests(unittest.TestCase):
    def test_velocity_and_singularity(self):
        x,y = velocity(1,1,0,math.pi/2,1,0)
        self.assertAlmostEqual(x,-1)
        self.assertAlmostEqual(y,1)
        for q in (0, .7, math.pi):
            (a,b),(c,d) = jacobian(2,3,.2,q)
            self.assertAlmostEqual(a*d-b*c, 6*math.sin(q))

    def test_finite_difference(self):
        def f(a,b):
            return (math.cos(a)+2*math.cos(a+b), math.sin(a)+2*math.sin(a+b))
        h=1e-6
        a,b=.3,.7
        expected=velocity(1,2,a,b,.4,-.2)
        approx=[(x-y)/(2*h) for x,y in zip(f(a+h*.4,b-h*.2),f(a-h*.4,b+h*.2))]
        for x,y in zip(expected,approx):
            self.assertAlmostEqual(x,y,places=7)
        with self.assertRaises(ValueError):
            jacobian(0,1,a,b)
