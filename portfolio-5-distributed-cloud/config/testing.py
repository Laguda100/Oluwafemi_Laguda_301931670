import unittest
import sys

# 1. Business Logic Function (fixed)
def calculate_shipping_cost(weight_kg):
    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")
    if weight_kg > 50:
        raise ValueError("Package exceeds the 50kg limit.")

    base_cost = 10.0
    excess_kg = max(0, weight_kg - 5)
    return base_cost + excess_kg * 2.0


# 2. TDD Unit Test Suite
class TestShippingCalculator(unittest.TestCase):
    def test_base_weight(self):
        # A 3kg package should cost exactly the base fee of $10.0
        self.assertEqual(calculate_shipping_cost(3.0), 10.0)

    def test_excess_weight(self):
        # A 10kg package: $10 base + (5kg excess * $2) = $20.0
        self.assertEqual(calculate_shipping_cost(10.0), 20.0)

    def test_invalid_weight_zero(self):
        with self.assertRaises(ValueError):
            calculate_shipping_cost(0)

    def test_overweight_rejection(self):
        with self.assertRaises(ValueError):
            calculate_shipping_cost(51.0)


if __name__ == "__main__":
    unittest.main()