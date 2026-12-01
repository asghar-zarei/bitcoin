# Bounded deterministic-generator seed scan — 2026-12-01

## Result

No matching seed was found in the tested ranges.

Eight candidate generator families were scanned over seeds `0..10,000,000` (10 million candidates per family, 80 million total), using the public solved-key sequence and the default byte layout (big-endian packing, seed encoding U64BE, counter big-endian, index base 0, skip 0).

| Generator | Seeds tested | Cascade matches |
|---|---:|---:|
| SplitMix64 | 10,000,000 | 0 |
| xorshift64* | 10,000,000 | 0 |
| 64-bit LCG | 10,000,000 | 0 |
| 32-bit LCG | 10,000,000 | 0 |
| MT19937 | 10,000,000 | 0 |
| Java Random | 10,000,000 | 0 |
| SHA-256(seed || counter) | 10,000,000 | 0 |
| SHA-256 hash chain | 10,000,000 | 0 |

The implementation was a local C++ port of the corresponding generator algorithms inspected in `YasharImandar/puzzle71-research/src/models/mod.rs` and `src/models/mt19937.rs`. MT19937 was compared against the reference seed-5489 vector in that source. The cascade compares only the exposed low `n-1` bits for each known puzzle; candidates rejected by any known puzzle are discarded immediately. No puzzle #71 private key was generated or found.

## Additional 32-bit layout tests

For MT19937 and the 32-bit LCG:
- Alternate packings `le`, `be-reversed`, and `le-reversed`: 1,000,000 seeds per packing and model; zero cascade matches.
- Default big-endian packing with stream skips 0–3: 1,000,000 seeds per skip and model; zero cascade matches.
- Default big-endian packing with stream skips 4–10: 100,000 seeds per skip and model; zero cascade matches.

For default big-endian packing, seed range `0..10,000,000`:
- MT19937: approximately 367,390 candidates/second.
- 32-bit LCG: approximately 887,223 candidates/second.

## Dataset boundary: puzzle 38

The third-party catalog used for this experiment includes puzzle #38, but #38 is explicitly labeled a **test pool** on the public puzzle catalog, not a standard member of the sequential puzzle series. Its key is public and valid for testing address derivation, but it was excluded from the sequential-wallet cascade to avoid imposing a non-sequence constraint. The scan used puzzles 1–37, 39–70, plus published checkpoint keys 75, 80, ..., 115 (78 records).

## Interpretation and limits

- These are bounded seed-prefix scans, not exhaustive 32-bit searches. Only the first 10 million values of each seed space were tested (about 0.233% of a 32-bit space).
- The additional packing and skip tests cover only the stated smaller ranges.
- A zero-hit result rejects only these exact model/layout/range combinations. It does not reject other seed ranges, other model variants, HMAC-SHA256 with a secret seed, BIP32, or other deterministic-wallet implementations.
- The scan uses the source-wallet low-bit cascade as a filter. It does not invert HASH160 and it does not search the full puzzle #71 private-key interval.
- Do not infer a key, seed, or probability distribution for puzzle #71 from these negative results.

## References

- Generator model implementation: https://github.com/YasharImandar/puzzle71-research/blob/main/src/models/mod.rs
- MT19937 implementation and reference vector: https://github.com/YasharImandar/puzzle71-research/blob/main/src/models/mt19937.rs
- Public catalog marks #38 as “Solved Test pool”: https://btcpuzzle.info/puzzles
- Public solved-key catalog: https://github.com/YasharImandar/puzzle71-research/blob/main/data/known_keys.csv
