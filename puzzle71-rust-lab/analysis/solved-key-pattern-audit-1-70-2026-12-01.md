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

The checked data supports the puzzle's stated interval construction, but does not reveal a usable recurrence or a deterministic-wallet seed. The most concrete new observation is the absence of the four restricted doubled hex digits, while another forum filter claim (no repeated pairs) is directly contradicted by nine keys. Treat all post-hoc text-pattern filters as exploratory only.

## Reproduction

Run:

```bash
python3 puzzle71-rust-lab/scripts/audit_solved_1_70_patterns.py puzzle71-rust-lab/data/seed_scan_keys.csv
```

The script uses a fixed Monte Carlo seed (`20261201`) and defaults to 200,000 trials. Increase `--trials` for a tighter calibration.
