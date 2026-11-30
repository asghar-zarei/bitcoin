# Public address-only reference set: puzzles 65–135

Date: 2026-11-30
Branch: `puzzle71-rust-lab`
Commit: `152cb2d9995d538fb242cd68245539cd72e3dccb`

## What was added

`data/reference_addresses_65_135.csv` contains 19 public reference records:
- puzzles 65–70 (six consecutive entries);
- puzzles 75, 80, 85, ..., 135 (thirteen five-step checkpoints).

The file contains only puzzle number, published P2PKH address, source URL, and solved status. It deliberately contains no private keys, WIFs, mnemonics, seeds, or public-key secrets.

## Source and verification boundary

All records were transcribed from the public BTC Puzzle list at https://btcpuzzle.info/puzzles. The source page identifies puzzle 71 as not found and lists the checkpoint puzzles above as solved. The new CSV was fetched back from GitHub after creation and its contents were checked against the submitted records.

This is a source-transcription check, not an independent cryptographic validation of the corresponding private keys. The CSV is address-only and is not yet consumed by the Rust key-derivation tests.

## Why this matters

This gives the research a clean, non-secret address reference layer for the 65–135 interval. It avoids mixing published addresses with private-key material and provides stable targets for future candidate-generator audits.

## Limitations and next gate

- This is not the complete 82-key solved reference set; it is the 19-record subset covering 65–70 and the five-step checkpoints 75–135.
- The complete consecutive solved set for puzzles 1–70 still needs a separate address-only extraction and source check.
- No generator, seed, root, derivation path, or mask transform is identified by these addresses alone.
- No Puzzle 71 candidate key was found. Puzzle 71 remains unsolved.

## CI

The commit was created on `puzzle71-rust-lab`. The commit-associated workflow lookup returned no runs; therefore this note does not claim that CI ran or passed for this data-only commit.
