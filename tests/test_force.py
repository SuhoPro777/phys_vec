import unittest
from phys_vec import Vector
from phys_vec.force import force, weight, gravity

class TestForce(unittest.TestCase):

    def test_force_vector(self):
        a = Vector(2,0,0)
        F = force(5, a)
        self.assertEqual(F.coord.x, 10)
        self.assertEqual(F.coord.y, 0)
        self.assertEqual(F.coord.z, 0)

    def test_weight(self):
        W = weight(10)
        self.assertEqual(W, 98.1)

    def test_gravity(self):
        F = gravity(1e3, 2e3, 10)
        expected = 6.67430e-11 * 1e3 * 2e3 / (10**2)
        self.assertAlmostEqual(F, expected)

if __name__ == "__main__":
    unittest.main()