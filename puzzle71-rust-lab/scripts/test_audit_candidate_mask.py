"""Unit tests for the local candidate-mask auditor."""
import unittest

from audit_candidate_mask import (
    EXPECTED_IDS,
    SECP256K1_N,
    apply_transform,
    parse_scalar,
)


class CandidateMaskTests(unittest.TestCase):
    def test_reference_id_set_is_exactly_82(self):
        self.assertEqual(len(EXPECTED_IDS), 82)
        self.assertIn(1, EXPECTED_IDS)
        self.assertIn(70, EXPECTED_IDS)
        self.assertIn(135, EXPECTED_IDS)
        self.assertNotIn(38, EXPECTED_IDS)
        self.assertNotIn(71, EXPECTED_IDS)
        self.assertNotIn(136, EXPECTED_IDS)

    def test_low_mask_uses_low_n_minus_one_bits(self):
        # Puzzle 4: force bit 3 and retain only the low three source bits.
        self.assertEqual(apply_transform(0b1101, 4, "low"), 0b1101)
        self.assertEqual(apply_transform(0b1000, 4, "low"), 0b1000)

    def test_high_mask_uses_top_n_minus_one_bits(self):
        # For puzzle 4, the top three bits of the 256-bit source are 101.
        source = 0b101 << 253
        self.assertEqual(apply_transform(source, 4, "high"), 0b1101)

    def test_puzzle_one_masks_to_one(self):
        self.assertEqual(apply_transform(0, 1, "low"), 1)
        self.assertEqual(apply_transform((1 << 255), 1, "high"), 1)

    def test_scalar_parser_accepts_hex_and_rejects_out_of_range(self):
        self.assertEqual(parse_scalar("01", "test"), 1)
        with self.assertRaises(ValueError):
            parse_scalar(format(SECP256K1_N, "x"), "test")


if __name__ == "__main__":
    unittest.main()
