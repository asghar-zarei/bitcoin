#!/usr/bin/env python3
"""Reproducible descriptive audit of solved Bitcoin Puzzle keys #1..#70.

Puzzle #38 is excluded because the public catalog labels it a test pool.
This script reads only public solved-key hex values and emits aggregate
statistics; it does not search for or derive any unsolved key.
"""
import argparse
import csv
import random
def has_triple(s):
    return any(s[i] == s[i+1] == s[i+2] for i in range(len(s)-2))

def repeated_pair(s):
    seen = set()
    for i in range(len(s)-1):
        pair = s[i:i+2]
        if pair in seen:
            return True
        seen.add(pair)
    return False

def restricted_double(s):
    return any(s[i] == s[i+1] and s[i] in "69ad" for i in range(len(s)-1))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path")
    ap.add_argument("--trials", type=int, default=200000)
    args = ap.parse_args()
    rows = {}
    with open(args.csv_path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            n = int(r["puzzle"])
            if 1 <= n <= 70 and n != 38:
                rows[n] = int(r["key_hex"], 16)
    expected = list(range(1, 38)) + list(range(39, 71))
    missing = [n for n in expected if n not in rows]
    if missing:
        raise SystemExit("missing puzzle IDs: " + ",".join(map(str, missing)))
    ids = expected
    keys = [rows[n] for n in ids]
    if any(k.bit_length() != n for n, k in zip(ids, keys)):
        raise SystemExit("bit-length invariant failed")

    positions = [(k - (1 << (n-1))) / float(1 << (n-1))
                 for n, k in zip(ids, keys)]
    weights = [(k & ((1 << (n-1))-1)).bit_count()
               for n, k in zip(ids, keys)]
    adjacent = [((a ^ b) & ((1 << n)-1)).bit_count() / n
                for (n, a), (m, b) in zip(zip(ids, keys), zip(ids[1:], keys[1:]))
                if m == n + 1]
    strings = [format(k, "x") for k in keys]
    triples = [n for n, s in zip(ids, strings) if has_triple(s)]
    repeats = [n for n, s in zip(ids, strings) if repeated_pair(s)]
    restricted = [n for n, s in zip(ids, strings) if restricted_double(s)]

    print(f"records={len(keys)}; puzzle38_excluded=true")
    print("all_bit_lengths_match=true")
    print(f"normalized_position_mean={sum(positions)/len(positions):.8f}")
    print(f"normalized_position_median={sorted(positions)[len(positions)//2]:.8f}")
    print(f"normalized_position_min={min(positions):.8f};max={max(positions):.8f}")
    print(f"free_bit_popcount_mean={sum(weights)/len(weights):.6f};min={min(weights)};max={max(weights)}")
    print("adjacent_hamming_normalized_mean=" + f"{sum(adjacent)/len(adjacent):.8f}")
    for width in (8, 12, 16, 24, 32, 64):
        mask = (1 << width) - 1
        vals = [k & mask for k in keys]
        print(f"low_{width}_bit_unique={len(set(vals))}/{len(vals)}")
    print("hex_triple_puzzles=" + (",".join(map(str, triples)) if triples else "none"))
    print("repeated_same_pair_puzzles=" + (",".join(map(str, repeats)) if repeats else "none"))
    print("restricted_66_99_aa_dd_puzzles=" + (",".join(map(str, restricted)) if restricted else "none"))

    # Fit affine recurrences on #1..#37 and validate on #39..#70.
    by_id = rows
    def fit_affine(train_ids, width):
        modulus = 1 << width
        mask = modulus - 1
        vals = [by_id[n] & mask for n in train_ids]
        for i in range(len(vals)-2):
            delta = (vals[i+1] - vals[i]) & mask
            if delta & 1:
                a = ((vals[i+2] - vals[i+1]) * pow(delta, -1, modulus)) & mask
                b = (vals[i+1] - a * vals[i]) & mask
                return a, b
        return None
    for width in (4, 8, 12, 16, 20, 24, 28, 32):
        train = list(range(width+1, 38))
        test = list(range(max(39, width+1), 71))
        if len(train) < 3 or len(test) < 3:
            continue
        model = fit_affine(train, width)
        if model is None:
            print(f"affine_low_{width}_bit=no_invertible_training_triple")
            continue
        a, b = model
        mask = (1 << width) - 1
        def mismatches(seq):
            vals = [by_id[n] & mask for n in seq]
            return sum(((a*vals[i] + b) & mask) != vals[i+1]
                       for i in range(len(vals)-1))
        print(f"affine_low_{width}_bit=train={mismatches(train)}/{len(train)-1};"
              f"holdout={mismatches(test)}/{len(test)-1}")

    # Post-hoc pattern calibration: random keys with exactly the same bit
    # widths, one forced high bit, and independent uniform lower bits.
    rng = random.Random(20261201)
    any_triple = any_restricted = any_repeat = 0
    absent_pair_counts = []
    for _ in range(args.trials):
        trial = [(1 << (n-1)) | rng.getrandbits(n-1) for n in ids]
        ss = [format(k, "x") for k in trial]
        any_triple += any(has_triple(s) for s in ss)
        any_restricted += any(restricted_double(s) for s in ss)
        any_repeat += any(repeated_pair(s) for s in ss)
        observed_pairs = {s[i:i+2] for s in ss for i in range(len(s)-1)}
        absent_pair_counts.append(256 - len(observed_pairs))
    print(f"monte_carlo_trials={args.trials};seed=20261201")
    print(f"p_no_triple_estimate={1-any_triple/args.trials:.8f}")
    print(f"p_no_restricted_double_estimate={1-any_restricted/args.trials:.8f}")
    print(f"p_no_repeated_pair_estimate={1-any_repeat/args.trials:.8f}")
    observed_pair_set = {s[i:i+2] for s in strings for i in range(len(s)-1)}
    observed_absent = 256 - len(observed_pair_set)
    tail = sum(x >= observed_absent for x in absent_pair_counts) / args.trials
    print(f"distinct_hex_pairs_observed={len(observed_pair_set)}/256")
    print(f"absent_hex_pair_count_observed={observed_absent}")
    print(f"random_absent_pair_count_mean={sum(absent_pair_counts)/args.trials:.6f}")
    print(f"p_random_absent_pairs_ge_observed={tail:.8f}")
    print("warning=post-hoc visual filters are not validated search constraints")

if __name__ == "__main__":
    main()
