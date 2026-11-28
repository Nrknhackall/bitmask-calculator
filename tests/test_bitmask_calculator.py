import unittest

from bitmask_calculator import combine_or, inspect_mask


class BitmaskTests(unittest.TestCase):
    def test_inspect_set_bits(self):
        result = inspect_mask(0b10100100, 8)
        self.assertEqual(result["set_bits"], [2, 5, 7])
        self.assertEqual(result["hex"], "0xA4")
        self.assertEqual(result["binary"], "10100100")

    def test_zero_mask(self):
        result = inspect_mask(0, 4)
        self.assertEqual(result["set_bits"], [])
        self.assertEqual(result["popcount"], 0)
        self.assertEqual(result["hex"], "0x0")

    def test_or_combine(self):
        result = combine_or([0b0011, 0b1100], 4)
        self.assertEqual(result["result"]["decimal"], 15)
        self.assertEqual(result["result"]["set_bits"], [0, 1, 2, 3])

    def test_overflow_rejected(self):
        with self.assertRaisesRegex(ValueError, "does not fit"):
            inspect_mask(256, 8)

    def test_negative_value_rejected(self):
        with self.assertRaisesRegex(ValueError, "non-negative"):
            inspect_mask(-1, 8)

    def test_width_bounds(self):
        with self.assertRaisesRegex(ValueError, "between 1 and 128"):
            inspect_mask(0, 0)


if __name__ == "__main__":
    unittest.main()
