import unittest
from simulation import rod


class ModelTests(unittest.TestCase):
    def test_tension_and_compression(self):
        s,e,d,u=rod(1000,1,.001,1e9)
        for x,y in zip((s,e,d,u),(1e6,.001,.001,.5)):
            self.assertAlmostEqual(x,y)
        self.assertAlmostEqual(rod(-1000,1,.001,1e9)[3],u)
        self.assertEqual(rod(0,1,.001,1e9),(0,0,0,0))

    def test_invalid(self):
        for args in [(1,0,1,1),(1,1,1,0),(100,1,1,1)]:
            with self.assertRaises(ValueError):
                rod(*args)
