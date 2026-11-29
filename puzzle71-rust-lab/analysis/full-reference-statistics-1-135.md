# Expanded reference-key statistics: puzzles 1–135

## Scope and source

This report summarizes publicly listed solved-key values for puzzle numbers 1–70 and the additional solved checkpoints 75, 80, ..., 135.

- Puzzle 38 is excluded because the source labels it as a test pool, not a standard puzzle.
- Puzzle 70 is counted once (it belongs to both ranges).
- Effective sample: 82 distinct reference keys: puzzles 1–37, 39–70, and 75–135 in steps of five.
- Source: https://btcpuzzle.info/puzzles (public puzzle list; retrieved 2026-11-30).
- No private-key values are reproduced in this report.

## Findings

### 1. Low-bit collisions

Across all 82 samples, the number of distinct residues was:

| Bits retained | Distinct residues | Collisions |
|---:|---:|---:|
| 8 | 73 | 9 |
| 12 | 82 | 0 |
| 16 | 82 | 0 |
| 24 | 82 | 0 |
| 32 | 82 | 0 |
| 48 | 82 | 0 |
| 64 | 82 | 0 |

All 82 values have distinct low 12 bits. This is not, by itself, evidence of a generator or seed: with 82 samples and a 4096-value residue space, zero collisions are not especially surprising.

### 2. Normalized positions in their puzzle intervals

For each puzzle n > 1, position was calculated as:

(k - 2^(n-1)) / 2^(n-1)

Across 81 values (puzzle 1 has a singleton interval and is excluded), the mean normalized position is 0.5156; minimum 0.0000; maximum 0.9780.

Counts in ten equal-width bins from 0 to 1 are:

[5, 7, 7, 10, 10, 6, 14, 9, 6, 7]

The distribution does not show a clear monotonic trend. The sample is not large enough to infer the original wallet-generation process.

### 3. Adjacent puzzle-key Hamming distances

For adjacent puzzle numbers 1–37 and 39–70, XOR was measured only over the lower n bits for the pair n and n+1. There are 67 adjacent pairs (the test-pool puzzle 38 is excluded). The mean normalized Hamming distance is 0.4945, close to the 0.5 expectation for unrelated random-looking bit strings. This does not support a simple visible bitwise progression.

For the checkpoint sequence 70, 75, ..., 135, the previously measured low-64-bit XOR Hamming distances average 33.38/64 = 0.5216 (13 transitions; range 26–40). Again, this looks broadly random-like rather than a simple low-bit progression.

### 4. Affine LCG checks

An exhaustive affine recurrence check of the form x[i+1] = a*x[i] + c (mod 2^m) was run on the complete consecutive segments 1–37 and 39–70 for m = 8, 12, 16, 24, and 32. Neither segment admits a single affine LCG fitting every consecutive sample at any tested width.

For the 70, 75, ..., 135 checkpoint sequence, even the first three low-bit residues rule out a single affine LCG modulo powers of two: the first difference is even while the next difference is odd, which is incompatible with the required parity evolution.

These results reject only these simple affine LCG models. They do not reject cryptographic deterministic-wallet constructions such as HMAC-based derivation, BIP32, or other cryptographic PRFs.

## Conclusion

The expanded reference set provides no evidence for a simple arithmetic, XOR, or affine-LCG rule that predicts the next puzzle key. The observed low bits and Hamming distances are compatible with pseudorandom-looking output. The creator's reported deterministic-wallet origin remains a hypothesis worth testing only when a concrete candidate derivation (seed, chain code, path, and serialization) can reproduce many known reference keys exactly.

Puzzle 71 remains unsolved; this analysis does not recover its private key.
