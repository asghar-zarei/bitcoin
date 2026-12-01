# Solved-key pattern audit: puzzles 1–70 (2026-12-01)

## Scope and input

This audit focuses on the publicly revealed private keys for puzzles #1–#70. Puzzle #38 is excluded because the public catalog labels it a **Solved Test pool**, not a normal member of the sequential puzzle series. The dataset contains 69 keys (#1–37 and #39–70), sourced from the repository's `seed_scan_keys.csv`. No unsolved key was searched for or derived.

## Results

| Test | Result |
|---|---:|
| Correct key bit length for its puzzle number | 69/69 |
| Normalized position mean in each puzzle interval | 0.514106 |
| Normalized position median | 0.501840 |
| Normalized position range | 0.000000–0.978010 |
| Mean normalized Hamming distance between adjacent keys over shared low bits | 0.494546 |
| Unique low 8-bit residues | 63/69 |
| Unique low 12-bit residues | 69/69 |
| Unique low 16, 24, 32 and 64-bit residues | 69/69 |

The normalized positions are broadly centered near 0.5 and span almost the full interval. This does not show a useful bias toward either end. Adjacent-key low-bit Hamming distance averages about 49.45%, which is consistent with unrelated-looking bit patterns rather than a visibly smooth numerical progression.

## Hex-text observations

Using the natural hexadecimal representation of each integer (without fixed-width zero padding):

- No key contains three identical adjacent hex characters.
- The claim that no key repeats the same adjacent pair is **false**: repeated pairs occur in puzzles #32, #37, #44, #49, #55, #58, #63, #66 and #67.
- No key contains `66`, `99`, `aa` or `dd`.
- Across all 256 possible adjacent hex-byte pairs, 229 occur at least once and 27 are absent; there are 569 adjacent-pair positions in the 69 natural-width key strings.

A reproducible Monte Carlo calibration (200,000 simulated 69-key sets, same bit lengths and forced top bit) estimated:

- No triple anywhere: 15.393%
- No `66`, `99`, `aa` or `dd` double anywhere: 0.033%
- No repeated adjacent pair anywhere: 0.0005%

These are approximate simulation frequencies, not p-values for a pre-registered hypothesis. The digit set was selected after inspecting the keys, so multiple-testing / selection bias applies. A broader calibration makes this explicit: in 200,000 random 69-key sets with the same bit widths, the mean number of absent adjacent hex pairs was 28.26; 65.1% of simulated sets had at least 27 absent pairs. Thus seeing 27 absent pairs overall is ordinary under this null model. The particular four absent pairs are not independent evidence because they were noticed after inspecting all 256 candidates. They do not identify a wallet, seed, or derivation algorithm and must not be used as a hard key-search filter.

## Multiple-testing check for adjacent hex pairs

The four-pair observation (`66`, `99`, `aa`, `dd`) initially looked rare if those four pairs had been specified before looking at the data. But the search actually inspected all 256 possible byte pairs and then highlighted four absences. Under 200,000 random sets with identical puzzle bit widths, the observed total of 27 absent pairs is unremarkable (mean 28.26; empirical probability of 27 or more absent pairs 65.1%). This corrects the interpretation of the earlier restricted-pair statistic: it is a post-hoc visual coincidence, not a validated structural fingerprint.

## Low-bit affine recurrence check

For widths 4, 8, 12, 16, 20, 24, 28 and 32, an affine recurrence modulo `2^w` was fitted on puzzles #1–#37 and tested unchanged on #39–#70. It failed every held-out transition: respectively 28/31, 31/31, 31/31, 31/31, 31/31, 31/31, 31/31 and 31/31 mismatches. Thus the simplest fixed-width affine-LCG explanation does not generalize from the first block to the second.

## Conclusion

The checked data supports the puzzle's stated interval construction, but does not reveal a usable recurrence or a deterministic-wallet seed. The absence of selected doubled hex digits is not unusual when calibrated against random keys of the same bit lengths (see follow-up tests). The forum filter claim that no key repeats an adjacent pair is directly contradicted by nine keys. Treat post-hoc text-pattern filters as exploratory only.

## Reproduction

Run:

```bash
python3 puzzle71-rust-lab/scripts/audit_solved_1_70_patterns.py puzzle71-rust-lab/data/seed_scan_keys.csv
```

The script uses a fixed Monte Carlo seed (`20261201`) and defaults to 200,000 trials. Increase `--trials` for a tighter calibration.


## Follow-up tests (same 69-key dataset)

Additional checks were run after the initial report:

- Spearman correlation between puzzle number and normalized interval position: rho = 0.188, p = 0.123. This is not statistically significant at the conventional 0.05 level.
- Pearson lag-1 correlation between normalized positions of consecutive puzzle keys: r = 0.0295. No visible adjacent-position persistence.
- Hex digit frequency across the 638-character aggregate: chi-square = 19.55, p = 0.190 (16 categories, uniform-frequency reference). No significant aggregate digit-frequency deviation was detected.
- Across the 69 natural-width hexadecimal strings, 27 of 256 possible adjacent hex pairs were absent. In 20,000 simulations drawing independent uniform keys from the same puzzle-specific intervals, the mean number of absent pairs was 28.23; 64.945% of simulated sets had at least 27 absent pairs. Thus the absence of 27 pairs is ordinary under this simple random-key null model. In particular, the four pairs 66, 99, aa, dd are not independently compelling evidence of a generator rule.
- The six available WIFs for puzzles 65–70 share their first 33 Base58 characters. This is explained by WIF serialization: the compressed-mainnet WIF encodes the 0x80 version, a 32-byte zero-padded private scalar, the 0x01 compression marker, and a checksum. Since these private scalars are only 65–70 bits, their many leading zero bytes create a long shared Base58 prefix. This is an encoding consequence of the puzzle's small keyspace, not evidence of a shared wallet seed.

### Updated interpretation

The additional tests do not reveal a statistically persuasive relation between puzzle index and normalized key position, nor a non-uniform aggregate hex-digit distribution. The previously highlighted missing bigrams are consistent with random keys of the same bit lengths. The shared WIF prefix is explained by standard serialization. At present, none of these observations justifies a candidate-key filter or a deterministic recurrence.
