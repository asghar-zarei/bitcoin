# Low-bit, XOR and recurrence checks: Bitcoin puzzles 70–135

## Scope and source

This report analyzes the 14 publicly published solved keys at puzzle numbers
70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130 and 135.
The source is the BTC Puzzle public puzzle list (accessed 2026-11-30).
The intervening puzzles are not treated as having known private keys unless the
public list explicitly marks them solved. In particular, this is not a claim
that every puzzle from 70 through 135 has a disclosed key.

The published keys were converted to integers for analysis. No private-key
values are reproduced in this report.

## Tests performed

1. Normalized position in each puzzle interval:
   (k - 2^(n-1)) / 2^(n-1).
2. Uniqueness of the low 8, 12, 16, 24, 32, 48 and 64 bits.
3. Hamming distance of the low-64-bit XOR between adjacent observed samples
   (adjacent here means puzzle numbers separated by five).
4. Constant additive-difference and constant-XOR tests on the low-bit
   sequences.
5. Affine linear-congruential recurrence test:
   x_(i+1) = a*x_i + c (mod 2^m), for m = 8, 16, 24, 32, 48, 64.

## Results

- All 14 low-bit suffixes are distinct at every tested width from 8 to 64 bits.
- The 13 adjacent low-64 XOR Hamming distances range from 26 to 40 bits;
  their mean is 33.38 bits (32 is the random-pair baseline for 64 bits).
- No constant additive difference or constant XOR step fits the observed
  sequence at any tested width.
- No affine LCG recurrence fits the observed sequence at any tested width.
  More strongly, the first three observed low-bit values already contradict
  an affine recurrence modulo 2^m for every tested m: the first two values
  have the same parity, while the second and third differ in parity. For an
  affine recurrence modulo a power of two, equal input parity must always
  produce equal output parity.
- The normalized interval positions range from 9.03% to 82.89%, with mean
  49.53%. They do not form a monotonic progression.

## Interpretation and limits

These checks reject simple models such as a fixed additive step, fixed XOR
step, and a single affine LCG acting on the low bits of the observed sequence.
They do not reject a cryptographic deterministic wallet, HMAC-based
derivation, hash-based PRNG, or other nonlinear generator. A deterministic
wallet sequence can look statistically random in these tests.

The sample is sparse (one solved key every five puzzle numbers), so this
analysis cannot establish the generator or predict any unsolved key. It also
does not test arbitrary nonlinear recurrences or unknown seed/chain-code
hypotheses.

## Next defensible step

Obtain and independently verify the complete published solved-key dataset,
then test candidate wallet derivation schemes against every known key in
sequence. Any candidate must reproduce all reference addresses and must not
be accepted based on matching only a few samples.
