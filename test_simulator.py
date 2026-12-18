import math
import unittest
from simulator import calculate


class CollisionTests(unittest.TestCase):
    def test_demo(self):
        elastic, inelastic = calculate(2, 3, 4, -1)
        self.assertEqual((elastic.v1, elastic.v2), (-2, 3))
        self.assertEqual((inelastic.v1, inelastic.v2), (1, 1))
        self.assertEqual(elastic.p_before, 5)
        self.assertEqual(elastic.k_before, 17.5)
        self.assertEqual(inelastic.energy_loss, 15)

    def test_equal_masses_exchange_velocities(self):
        elastic, _ = calculate(3, 3, -7, 2)
        self.assertEqual((elastic.v1, elastic.v2), (2, -7))

    def test_zero_momentum(self):
        elastic, inelastic = calculate(2, 2, 4, -4)
        self.assertTrue(elastic.momentum_ok)
        self.assertEqual(inelastic.k_after, 0)
        self.assertEqual(inelastic.loss_percent, 100)

    def test_invalid_inputs(self):
        for values in ((0, 1, 0, 0), (-1, 1, 0, 0), (1, 0, 0, 0),
                       (1, 1, math.nan, 0), (1, math.inf, 1, 0)):
            with self.subTest(values=values), self.assertRaises(ValueError):
                calculate(*values)


if __name__ == "__main__":
    unittest.main()
