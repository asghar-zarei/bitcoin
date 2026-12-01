#!/usr/bin/env python3
"""Aggregate statistics for the public solved BTC puzzle keys.

This report is run in CI after the Rust key/address verifier succeeds.

The input JSON is downloaded to an ephemeral CI runner. This script never
prints or writes private-key values; it emits aggregate diagnostics only.
"""
import hashlib
import json
import sys

ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
EXPECTED = list(range(1, 38)) + list(range(39, 71)) + list(range(75, 136, 5))


def b58decode(text):
    number = 0
    for char in text:
        if char not in ALPHABET:
            raise ValueError("invalid Base58 character")
        number = number * 58 + ALPHABET.index(char)
    raw = number.to_bytes((number.bit_length() + 7) // 8, "big") if number else b""
    return b"\x00" * (len(text) - len(text.lstrip("1"))) + raw


def secret_int(value):
    value = value.strip()
    candidate = value[2:] if value.startswith("0x") else value
    if candidate and len(candidate) <= 64 and all(c in "0123456789abcdefABCDEF" for c in candidate):
        return int(candidate, 16)
    raw = b58decode(value)
    if len(raw) != 38 or raw[0] != 0x80 or raw[33] != 0x01:
        raise ValueError("privateKey is not compressed mainnet WIF or 32-byte hex")
    check = hashlib.sha256(hashlib.sha256(raw[:34]).digest()).digest()[:4]
    if raw[34:] != check:
        raise ValueError("WIF checksum mismatch")
    return int.from_bytes(raw[1:33], "big")


def main(path):
    with open(path, "r", encoding="utf-8") as handle:
        payload = json.load(handle)
    if not isinstance(payload, list):
        raise ValueError("API payload must be a JSON array")

    records = {}
    for item in payload:
        if not isinstance(item, dict):
            continue
        puzzle = item.get("code")
        if not isinstance(puzzle, int) or puzzle not in EXPECTED:
            continue
        if puzzle in records:
            raise ValueError(f"duplicate puzzle record: {puzzle}")
        key_text = item.get("privateKey")
        address = item.get("targetWalletAddress")
        if not isinstance(key_text, str) or not isinstance(address, str):
            raise ValueError(f"missing key/address for puzzle {puzzle}")
        key = secret_int(key_text)
        if key.bit_length() != puzzle:
            raise ValueError(f"puzzle {puzzle}: key bit length {key.bit_length()} != {puzzle}")
        records[puzzle] = (key, address)

    missing = [n for n in EXPECTED if n not in records]
    if missing:
        raise ValueError("missing puzzle records: " + ",".join(map(str, missing)))
    ordered = [(n, records[n][0]) for n in EXPECTED]

    print("solved_reference_count=82")
    print("all_key_bit_lengths_match_puzzle_numbers=true")

    for width in (8, 12, 16, 24, 32, 48, 64):
        residues = {key & ((1 << width) - 1) for _, key in ordered}
        print(f"low_{width}_bit_distinct={len(residues)}")
        print(f"low_{width}_bit_collisions={82 - len(residues)}")

    positions = []
    bins = [0] * 10
    for n, key in ordered:
        if n == 1:
            continue
        fraction = (key - (1 << (n - 1))) / float(1 << (n - 1))
        positions.append(fraction)
        index = min(9, int(fraction * 10))
        bins[index] += 1
    print(f"normalized_position_count={len(positions)}")
    print(f"normalized_position_mean={sum(positions) / len(positions):.8f}")
    print(f"normalized_position_min={min(positions):.8f}")
    print(f"normalized_position_max={max(positions):.8f}")
    print("normalized_position_decile_counts=" + ",".join(map(str, bins)))

    def hamming_pairs(pairs, width):
        mask = (1 << width) - 1
        distances = [((a ^ b) & mask).bit_count() for a, b in pairs]
        if not distances:
            return "none"
        return (
            f"count={len(distances)},mean={sum(distances) / len(distances):.6f},"
            f"min={min(distances)},max={max(distances)}"
        )

    by_id = dict(ordered)
    adjacent = []
    for n in list(range(1, 37)) + list(range(39, 70)):
        distance = ((by_id[n] ^ by_id[n + 1]) & ((1 << n) - 1)).bit_count()
        adjacent.append(distance / n)
    print(
        "adjacent_consecutive_puzzle_normalized_hamming="
        f"count={len(adjacent)},mean={sum(adjacent) / len(adjacent):.8f},"
        f"min={min(adjacent):.8f},max={max(adjacent):.8f}"
    )
    checkpoints = [(by_id[n], by_id[n + 5]) for n in range(70, 135, 5)]
    print("checkpoint_hamming_low_64_bits=" + hamming_pairs(checkpoints, 64))

    # Audit the proposed fixed 32-one filter across every solved puzzle 1..70.
    # Count only the n-1 unconstrained low bits; the leading range bit is forced.
    low_weight_rows = [
        (n, (by_id[n] & ((1 << (n - 1)) - 1)).bit_count())
        for n in list(range(1, 38)) + list(range(39, 71))
    ]
    low_weights = [weight for _, weight in low_weight_rows]
    histogram = {}
    for weight in low_weights:
        histogram[weight] = histogram.get(weight, 0) + 1
    print(
        "puzzles_1_70_low_bit_popcounts="
        + ",".join(f"{n}:{weight}" for n, weight in low_weight_rows)
    )
    print(
        "puzzles_1_70_low_bit_popcount_summary="
        f"count={len(low_weights)},mean={sum(low_weights) / len(low_weights):.6f},"
        f"min={min(low_weights)},max={max(low_weights)},"
        f"equal_32={sum(weight == 32 for weight in low_weights)}"
    )
    print(
        "puzzles_1_70_low_bit_popcount_histogram="
        + ",".join(f"{weight}:{histogram[weight]}" for weight in sorted(histogram))
    )
    checkpoint_ids = list(range(70, 136, 5))
    checkpoint_weights = [
        (n, (by_id[n] & ((1 << (n - 1)) - 1)).bit_count())
        for n in checkpoint_ids
    ]
    print(
        "checkpoint_low_bit_popcounts="
        + ",".join(f"{n}:{weight}" for n, weight in checkpoint_weights)
    )

    # Test a simple affine LCG hypothesis on fixed-width low-bit projections.
    # Under T_low, every puzzle n >= width+1 exposes the same low-width
    # projection of its source-wallet scalar. Fit only on puzzles 1..37,
    # then validate unchanged parameters on the held-out 39..70 sequence.
    def fit_affine_mod_power_two(rows, width):
        modulus = 1 << width
        mask = modulus - 1
        values = [by_id[n] & mask for n in rows]
        for i in range(len(values) - 2):
            delta = (values[i + 1] - values[i]) & mask
            if delta & 1:
                multiplier = (
                    ((values[i + 2] - values[i + 1]) * pow(delta, -1, modulus))
                    & mask
                )
                increment = (values[i + 1] - multiplier * values[i]) & mask
                return multiplier, increment
        return None

    for width in (8, 12, 16, 20, 24, 28, 32):
        train_ids = list(range(width + 1, 38))
        test_ids = list(range(max(39, width + 1), 71))
        if len(train_ids) < 3 or len(test_ids) < 3:
            print(f"affine_lcg_low_{width}_bit=insufficient_samples")
            continue
        model = fit_affine_mod_power_two(train_ids, width)
        if model is None:
            print(f"affine_lcg_low_{width}_bit=no_invertible_training_triple")
            continue
        multiplier, increment = model
        mask = (1 << width) - 1

        def recurrence_mismatches(ids):
            values = [by_id[n] & mask for n in ids]
            return sum(
                ((multiplier * values[i] + increment) & mask) != values[i + 1]
                for i in range(len(values) - 1)
            )

        train_mismatches = recurrence_mismatches(train_ids)
        test_mismatches = recurrence_mismatches(test_ids)
        print(
            f"affine_lcg_low_{width}_bit="
            f"train_pairs={len(train_ids)-1},train_mismatches={train_mismatches},"
            f"holdout_pairs={len(test_ids)-1},holdout_mismatches={test_mismatches},"
            f"holdout_exact={test_mismatches == 0}"
        )

    # Check whether the observed low-bit source projections are literally
    # consecutive integers. This is distinct from consecutive HD child indices.
    for width in (8, 16, 24, 32):
        mask = (1 << width) - 1
        ids = list(range(width + 1, 38)) + list(range(max(39, width + 1), 71))
        deltas = [
            ((by_id[n + 1] & mask) - (by_id[n] & mask)) & mask
            for n in ids if n + 1 in by_id and n + 1 == (n + 1)
        ]
        plus_one = sum(delta == 1 for delta in deltas)
        print(
            f"consecutive_scalar_delta_low_{width}_bit="
            f"pairs={len(deltas)},delta_plus_one={plus_one}"
        )

    low64 = [key & ((1 << 64) - 1) for _, key in ordered]
    bit_counts = [sum((value >> bit) & 1 for value in low64) for bit in range(64)]
    print("low64_bit_ones_min=" + str(min(bit_counts)))
    print("low64_bit_ones_max=" + str(max(bit_counts)))
    print("low64_bit_ones_mean=" + f"{sum(bit_counts) / 64:.6f}")
    print("private_key_material_emitted=false")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: reference_stats.py <puzzle-all.json>")
    try:
        main(sys.argv[1])
    except Exception as exc:
        print(f"reference_stats_error={exc}", file=sys.stderr)
        raise SystemExit(1)
