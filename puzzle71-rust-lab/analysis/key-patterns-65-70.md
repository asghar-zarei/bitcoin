# Puzzle 71 research: key-position and bit-pattern check

This note records arithmetic checks only. It does not claim a generator or recover Puzzle 71.

## Verified inputs currently in reference_keys.csv

For each puzzle n, the interval is [2^(n-1), 2^n). The normalized position is:

(position) = (k - 2^(n-1)) / 2^(n-1).

| Puzzle | Private key hex | Bit length | Position in interval |
|---:|---|---:|---:|
| 65 | 1A838B13505B26867 | 65 | 65.711505% |
| 66 | 2832ED74F2B5E35EE | 66 | 25.621674% |
| 67 | 730FC235C1942C1AE | 67 | 79.783683% |
| 68 | BEBB3940CD0FC1491 | 68 | 49.008861% |
| 69 | 101D83275FB2BC7E0C | 69 | 0.720516% |
| 70 | 349B84B6431A6C4EF1 | 70 | 64.398418% |

All six values have the expected bit length and lie in their corresponding intervals.

## What the comparison says

- The six interval positions do not show a simple monotonic progression.
- Their low 64-bit suffixes are:
  - 65: a838b13505b26867
  - 66: 832ed74f2b5e35ee
  - 67: 30fc235c1942c1ae
  - 68: ebb3940cd0fc1491
  - 69: 1d83275fb2bc7e0c
  - 70: 9b84b6431a6c4ef1
- Consecutive differences and XORs do not reveal an obvious constant-step or simple recurrence from this small sample.
- The common WIF prefix is expected when 32-byte private scalars have many leading zero bytes and are encoded as compressed mainnet WIF. It is not evidence by itself of a shared seed.

## Provisional values mentioned for puzzles 75, 80, 85

The following values were mentioned in conversation, but their source entries, corresponding addresses, and WIFs have not yet been independently checked against the puzzle dataset. They are therefore excluded from the verified CSV and from any generator-fitting conclusion.

| Puzzle | Provisional key hex | Bit length | Position in interval |
|---:|---|---:|---:|
| 75 | 4c5ce114686a1336e07 | 75 | 19.316890% |
| 80 | ea1a5c66dcc11b5ad180 | 80 | 82.892947% |
| 85 | 11720c4f018d51b8cebba8 | 85 | 9.034377% |

## Next defensible experiment

Before fitting a deterministic-wallet or PRNG hypothesis, add independently sourced rows with puzzle number, exact private-key hex, address, and published WIF. Verify each row by deriving both the compressed P2PKH address and compressed WIF. Then test candidate generators against the entire known set, withholding at least one puzzle as a blind validation point.

Puzzle 71 remains unsolved. Its address reveals HASH160, not the public key, so a public-key discrete-log kangaroo method cannot be applied directly to this target.
