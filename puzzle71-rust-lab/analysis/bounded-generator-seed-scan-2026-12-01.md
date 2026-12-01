# Bounded deterministic-generator seed scan — 2026-12-01

## Result

No matching seed was found in the tested ranges.

Seven candidate generator families were scanned over seeds `0..10,000,000` (10 million candidates each, 70 million total), using the public solved-key sequence and the default byte layout (big-endian packing, seed encoding U64BE, counter big-endian, index base 0, skip 0). The 32-bit LCG was then exhaustively scanned over its entire `0..2^32-1` seed space (4,294,967,296 candidates) with a separate dedicated implementation using the exact `state = seed` initialization and LCG constants from the research source.

| Generator | Seeds tested | Cascade matches |
|---|---:|---:|
| SplitMix64 | 10,000,000 | 0 |
| xorshift64* | 10,000,000 | 0 |
| 64-bit LCG | 10,000,000 | 0 |
| 32-bit LCG | 4,294,967,296 (complete 32-bit seed space) | 0 |
| MT19937 | 10,000,000 | 0 |
| Java Random | 10,000,000 | 0 |
| SHA-256(seed || counter) | 10,000,000 | 0 |
| SHA-256 hash chain | 10,000,000 | 0 |

The implementation was a local C++ port of the corresponding generator algorithms inspected in `YasharImandar/puzzle71-research/src/models/mod.rs` and `src/models/mt19937.rs`. MT19937 was compared against the reference seed-5489 vector in that source. The LCG32 exhaustive scan used a dedicated implementation with `state = seed`, multiplier `1664525`, and increment `1013904223`; it covered the complete 32-bit seed domain in five non-overlapping chunks. The cascade compares only the exposed low `n-1` bits for each known puzzle; candidates rejected by any known puzzle are discarded immediately. No puzzle #71 private key was generated or found.

## Additional 32-bit layout tests

For MT19937 and the 32-bit LCG:
- All four packings (`be`, `le`, `be-reversed`, `le-reversed`): 1,000,000 seeds per packing and model; zero cascade matches.
- Default big-endian packing with stream skips 0–3: 1,000,000 seeds per skip and model; zero cascade matches.
- Default big-endian packing with stream skips 4–10: 100,000 seeds per skip and model; zero cascade matches.

For default big-endian packing, seed range `0..10,000,000`:
- MT19937: approximately 367,390 candidates/second.
- 32-bit LCG: approximately 32 million candidates/second during the exhaustive scan.

## HMAC-SHA256 deterministic-wallet candidate

Inspected the public `DOGEDASH/puzzle-generator` implementation. Its two variants use:
- v1: HMAC-SHA256 with the literal seed argument as the HMAC key and a 2-byte big-endian puzzle index starting at 1.
- v2: HMAC-SHA256 with either SHA256(passphrase) or a decoded 32-byte hexadecimal seed as key, and a 4-byte big-endian puzzle index starting at 1.

I tested six numeric seed encodings over `0..10,000,000` (10 million candidates each, 60 million total), comparing the masked low bits against the 80-record catalog through puzzle #125:

| HMAC variant | Seed encoding | Index width | Candidates | Matches |
|---|---|---:|---:|---:|
| v1 | decimal ASCII | 2 bytes | 10,000,000 | 0 |
| v1 | 8-digit hex ASCII | 2 bytes | 10,000,000 | 0 |
| v1 | 64-digit zero-padded hex ASCII | 2 bytes | 10,000,000 | 0 |
| v2 | decimal passphrase, SHA256-hashed | 4 bytes | 10,000,000 | 0 |
| v2 | 8-digit hex passphrase, SHA256-hashed | 4 bytes | 10,000,000 | 0 |
| v2 | 64-digit hex decoded to 32 raw bytes | 4 bytes | 10,000,000 | 0 |

I also tested the literal strings `SatoshiNakamotoPuzzle`, `SatoshiNakamotoPuzzle71`, `satoshi_rising`, `saatoshi_rising`, `BitcoinPuzzle`, and `bitcoinpuzzle` under the v1 and v2 layouts; none matched the reference cascade.

This does **not** rule out HMAC-SHA256 with a different high-entropy seed or an untested seed representation. The numeric prefix is bounded, not a full 32-bit HMAC-key search.

Reproducible source added: `puzzle71-rust-lab/scripts/scan_hmac_seed_prefix.cpp`.

Reference implementation inspected: https://github.com/DOGEDASH/puzzle-generator/blob/main/src/deterministic_wallet.cpp and https://github.com/DOGEDASH/puzzle-generator/blob/main/src/deterministic_wallet_v2.cpp

## Dataset boundary: puzzle 38

The third-party catalog used for this experiment includes puzzle #38, but #38 is explicitly labeled a **test pool** on the public puzzle catalog, not a standard member of the sequential puzzle series. Its key is public and valid for testing address derivation, but it was excluded from the sequential-wallet cascade to avoid imposing a non-sequence constraint. The exhaustive scan itself used puzzles 1–37, 39–70, plus checkpoints 75, 80, ..., 115 (78 records). After the scan, public checkpoints #120 and #125 were added to the repository's scanner CSV, bringing the reproducible catalog to 80 records. Since the full 32-bit LCG scan found no seed matching the weaker 78-record filter, no seed can match the strengthened 80-record filter either. Checkpoints #130 and #135 are not included in this u128-based scanner because their free-bit widths exceed 128.

## Interpretation and limits

- The 32-bit LCG result is exhaustive only for the exact default layout (big-endian packing, skip 0). The other seven generator families were tested only over seed prefixes `0..10,000,000`; MT19937 was not exhaustively searched.
- The additional packing and skip tests cover only the stated smaller ranges.
- A zero-hit result rejects only these exact model/layout/range combinations. It does not reject other MT19937 seed values, other packing/skip variants beyond the stated bounded tests, HMAC-SHA256 with a secret seed, BIP32, or other deterministic-wallet implementations.
- The scan uses the source-wallet low-bit cascade as a filter. It does not invert HASH160 and it does not search the full puzzle #71 private-key interval.
- Do not infer a key, seed, or probability distribution for puzzle #71 from these negative results.

## References

- Generator model implementation: https://github.com/YasharImandar/puzzle71-research/blob/main/src/models/mod.rs
- MT19937 implementation and reference vector: https://github.com/YasharImandar/puzzle71-research/blob/main/src/models/mt19937.rs
- Public catalog marks #38 as “Solved Test pool”: https://btcpuzzle.info/puzzles
- Public solved-key catalog: https://github.com/YasharImandar/puzzle71-research/blob/main/data/known_keys.csv


## Reproducible scanner added to the user's repository

- Reference data: `puzzle71-rust-lab/data/seed_scan_keys.csv` (80 public sequence/checkpoint records through #125; excludes the #38 test pool).
- C++ scanner: `puzzle71-rust-lab/scripts/scan_lcg32_seed_space.cpp`.
- GitHub Actions workflow: `.github/workflows/puzzle71-generator-seed-audit.yml` builds the independent Rust engine and includes a full 32-bit LCG scan.
