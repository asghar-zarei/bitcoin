# Independently recomputed statistics for 82 solved puzzle references

Date: 2026-12-01
Branch: `puzzle71-rust-lab`
Status: aggregate statistics successfully recomputed in GitHub Actions from the public puzzle API.

## Scope and validation

The script `scripts/reference_stats.py` reads the official public puzzle API response on an ephemeral GitHub Actions runner. It extracts the published private scalar for the 82 standard solved puzzle IDs, but never prints or writes key material. The Rust `verify-api` command runs first and independently derives each compressed P2PKH address, requiring an exact match to the API's `targetWalletAddress`.

Expected IDs:
- puzzles 1–37;
- puzzles 39–70;
- checkpoints 75, 80, 85, ..., 135.

Puzzle 38 is excluded because it is a test pool; Puzzle 71 is unsolved.

Both the Push and Pull Request CI runs passed every step, including API download, exact key-to-address verification, aggregate statistics, and `cargo test --all-targets`:
- Push: https://github.com/asghar-zarei/bitcoin/actions/runs/46629443535
- Pull Request: https://github.com/asghar-zarei/bitcoin/actions/runs/46629452008

## Verified key properties

- Verified reference key/address pairs: 82/82.
- All 82 private scalars have a bit length equal to their puzzle number.
- No private-key values are printed or stored by the statistics script.

### Distinct low-bit residues

| Retained low bits | Distinct residues | Collisions |
|---:|---:|---:|
| 8 | 73 | 9 |
| 12 | 82 | 0 |
| 16 | 82 | 0 |
| 24 | 82 | 0 |
| 32 | 82 | 0 |
| 48 | 82 | 0 |
| 64 | 82 | 0 |

All 82 samples have distinct low 12-bit residues. This is not evidence of a particular generator or seed: with 82 samples and 4096 possible residues, zero collisions are not surprising.

## Position within each puzzle interval

For each puzzle number n > 1, normalized position is:

`(k - 2^(n-1)) / 2^(n-1)`

Puzzle 1 is excluded because its interval contains only one value.

- Sample count: 81
- Mean: 0.51559273
- Minimum: 0.00000000
- Maximum: 0.97801048
- Decile counts from [0,1): `5,7,7,10,10,6,14,9,6,7`

This distribution has no obvious monotonic trend. It does not identify the source wallet or masking operation.

## Hamming-distance diagnostics

### Consecutive puzzle numbers

For adjacent pairs in 1–37 and 39–70 (67 pairs), XOR was measured only over the lower n bits of the pair (n, n+1), then divided by n:

- Mean normalized Hamming distance: 0.49454594
- Minimum: 0
- Maximum: 1

This is close to the 0.5 expectation for unrelated random-looking bit strings. It does not support a simple visible bitwise progression.

### Solved checkpoint sequence

For 70, 75, 80, ..., 135, the low-64-bit XOR Hamming distances across 13 transitions were:

- Mean: 33.384615 out of 64 (0.521634)
- Minimum: 26
- Maximum: 40

Again, this does not reveal a simple low-bit progression.

### Low-64-bit per-position counts

Across all 82 zero-padded scalars, the number of set bits at each of the 64 low-bit positions ranged from 10 to 49; the mean count across positions was 25.65625. These raw counts are affected by differing puzzle bit lengths, so they should not be interpreted as a balanced 82-sample Bernoulli test at every bit position.

## What this does not establish

- No source-wallet seed, root key, chain code, MPK/xpub, or derivation path has been recovered.
- The exact leading-zero mask transform is not proven.
- This statistics script does not implement a full affine-LCG recurrence audit; no LCG rejection claim is made from this CI run.
- These statistics do not select Casascius C1/C2, Electrum 1.x, Armory HD, BIP32, or any other deterministic generator. Cryptographic PRFs can produce random-looking sequences.
- No candidate key for Puzzle 71 was found.

## Reproducibility

- Script: `scripts/reference_stats.py`
- Workflow: `.github/workflows/puzzle71-rust-lab.yml`
- The API JSON is downloaded to `/tmp` on the ephemeral runner. The report stores aggregate metrics only.
