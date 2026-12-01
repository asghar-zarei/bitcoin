# Sequence-model audit — 2026-12-01

## Scope and reproducibility

This audit uses the public solved private scalars for puzzle IDs 1–37 and 39–70 (69 records). Puzzle 38 is excluded because it is the test-pool address, not part of the standard solved sequence. The current CI job independently verified all 82 standard solved key/address pairs by deriving their compressed P2PKH addresses from the published keys. CI run: https://github.com/asghar-zarei/bitcoin/actions/runs/46717878619

The analysis assumes the leading-bit mask interpretation:

`P_n = 2^{n-1} | (K_n & (2^{n-1}-1))`

For any fixed width `w`, every puzzle with `n >= w+1` exposes the same low-`w` projection of its source scalar `K_n`.

## Affine LCG test

Tested the simple recurrence:

`x_(i+1) = (a*x_i + c) mod 2^w`

for widths 8, 12, 16, 20, 24, 28, and 32 bits.

- Training set: consecutive puzzle IDs `w+1 .. 37`.
- Holdout set: consecutive puzzle IDs `39 .. 70`.
- For each width, parameters were derived from the first training triple whose first difference was odd (therefore invertible modulo `2^w`).
- The fitted parameters were then kept fixed for all remaining training and holdout pairs.
- Puzzle 38 was not bridged or used.

| Width | Training pairs | Training mismatches | Holdout pairs | Holdout mismatches |
|---:|---:|---:|---:|---:|
| 8 | 28 | 26 | 31 | 31 |
| 12 | 24 | 21 | 31 | 31 |
| 16 | 20 | 18 | 31 | 31 |
| 20 | 16 | 14 | 31 | 31 |
| 24 | 12 | 10 | 31 | 31 |
| 28 | 8 | 6 | 31 | 31 |
| 32 | 4 | 2 | 31 | 31 |

**Result:** no tested affine LCG model fits even its training sequence, and none predicts a single holdout transition. This rejects this simple LCG family under the tested low-bit projection. It does not reject cryptographic deterministic wallets such as HMAC-based or BIP32-style derivation.

## Literal consecutive-integer test

Checked whether adjacent source projections differ by exactly +1 modulo the tested width:

| Width | Adjacent pairs | +1 transitions |
|---:|---:|---:|
| 8 | 59 | 0 |
| 16 | 51 | 0 |
| 24 | 43 | 0 |
| 32 | 35 | 0 |

This rejects a literal consecutive-integer scalar sequence in the tested projections. It does not contradict the creator's phrase “consecutive keys from a deterministic wallet”, which normally means consecutive derivation indices, not consecutive integer scalars.

## Bit-plane diagnostics

Across bit positions 0–31, with each bit tested only where it is visible in the puzzle's low-bit projection:

- Mean one-bit fraction across bit planes: 0.4872.
- Mean adjacent-transition fraction: 0.5028.

These are descriptive diagnostics only. Sample sizes vary by bit position and the observations are not independent; they do not identify a generator or prove cryptographic randomness.

## HMAC-SHA256 candidate found in public discussion

A third-party reconstruction repository implements a plausible family: HMAC-SHA256(master seed, index), followed by retaining low bits and setting the puzzle's leading range bit. However, the repository itself says the proposed historical implementation is only what its author believes was likely, and explicitly allows that the creator may have used a different method.

The two source variants are not even identical:
- `src/deterministic_wallet.cpp` uses a 2-byte big-endian index and the supplied seed string directly as the HMAC key.
- `src/deterministic_wallet_v2.cpp` uses a 4-byte big-endian index and SHA-256 hashes non-hex passphrases before using them as the HMAC key.

Its README describes the 4-byte variant as likely historical, but also says the creator may have used an entirely different method. This is a modern hypothesis, not primary evidence from the creator. Neither source file supplies the creator's actual seed.

References:
- Creator's 2017 statement: https://bitcointalk.org/index.php?topic=1306983.msg18765941
- Third-party reconstruction README: https://github.com/DOGEDASH/puzzle-generator
- 2-byte variant: https://github.com/DOGEDASH/puzzle-generator/blob/main/src/deterministic_wallet.cpp
- 4-byte variant: https://github.com/DOGEDASH/puzzle-generator/blob/main/src/deterministic_wallet_v2.cpp

## BIP39/BIP32 seed-search attempt found

A separate public script, `iceland2k14/btc_words/seed_puzzle.py`, tries random 128-bit BIP39 mnemonics, converts them with PBKDF2-HMAC-SHA512, derives BIP32 children on `m/44'/0'/0'/0/(n-1)`, and applies a low-bit mask. It checks a small known-key set for puzzles 20–30 while generating random mnemonics.

This is evidence that the BIP39/BIP32 family has been explored by the community, not evidence that the puzzle creator used that path. The script does not disclose a successful mnemonic; random 128-bit entropy search is not a practical way to recover the creator's seed.

Reference: https://github.com/iceland2k14/btc_words/blob/main/seed_puzzle.py

## Conclusion and next gate

1. Reject the fixed-32-one rule as a generator law.
2. Reject the tested simple affine-LCG family and literal +1 scalar progression.
3. Keep HMAC-SHA256 and standard HD-wallet derivation as unverified candidates; the observed low-bit outputs are compatible with pseudorandom derivation but cannot reveal a strong seed.
4. Do not run blind seed/passphrase brute force. Without a credible seed source, this is not a tractable search.
5. Any future seed/generator candidate must reproduce every available solved scalar exactly under one fixed index convention and mask. Address-prefix or partial matches are not acceptance criteria.
6. Puzzle 71 remains unsolved; this audit has not found its private key.


## Independent seed scan automation

Added `.github/workflows/puzzle71-generator-seed-audit.yml` to build the independent YasharImandar research engine, verify its catalog, benchmark MT19937/LCG32, scan the first million seeds for all eight model families, extend MT19937 and LCG32 to ten million seeds, and test alternate byte-packing and child-index conventions. This is a bounded candidate search, not a full 32-bit exhaustion and not evidence of a match until CI logs confirm the results.
