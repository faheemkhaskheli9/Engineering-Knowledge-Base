import unittest
from simulation import section


class ModelTests(unittest.TestCase):
    def test_equilibrium_and_moment(self):
        for x in (0,.5,1,1.5,2):
            a,b,v,m=section(2,100,x)
            self.assertEqual(a+b,100)
            self.assertAlmostEqual(m,section(2,100,2-x)[3])
        self.assertEqual(section(2,100,1)[3],50)
        self.assertEqual(section(2,100,0)[3],0)
        self.assertEqual(section(2,100,2)[3],0)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            section(2,100,3)
