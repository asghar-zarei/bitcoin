# Complete public address-only reference audit

Date: 2026-11-30
Branch: `puzzle71-rust-lab`

## Dataset

File: `data/reference_addresses_solved_1_135.csv`

The file now contains 82 public address records:
- puzzles 1–37;
- puzzles 39–70;
- checkpoints 75, 80, 85, ..., 135.

Puzzle 38 is excluded because the source labels it as a test pool. Puzzle 71 is excluded because it remains unsolved.

The CSV contains only puzzle number, public P2PKH address, source URL, and status. It contains no private keys, WIFs, mnemonics, seeds, or extended private keys.

## Checks performed

- The updated CSV was fetched back from GitHub after writing.
- Record count: 82.
- Puzzle-number count after deduplication: 82.
- Address count after deduplication: 82.
- All 82 addresses decoded as 25-byte Base58Check mainnet P2PKH payloads with version byte `0x00` and valid four-byte double-SHA256 checksums in an independent local validation pass.
- A Rust unit test was added to check the CSV schema, expected puzzle-number sequence, unique addresses, mainnet P2PKH version, and Base58Check checksums.

## Source

The records are transcribed from the public BTC Puzzle list:
https://btcpuzzle.info/puzzles

The site's API documentation describes public puzzle-data endpoints and confirms that the puzzle list includes completed puzzles. The detailed puzzle list identifies #71 as still being scanned and identifies #38 as the test pool.

## What this does and does not prove

A valid Base58Check checksum proves that each string is a well-formed address; it does not independently prove that the address belongs to the stated puzzle number or that a private key has been correctly recovered. The puzzle-number/address mapping is sourced from the published list.

This dataset is an address-only validation layer. It does not reveal the original deterministic-wallet seed, root key, chain code, derivation path, or mask transform. It does not reduce the 2^70 candidate space for Puzzle 71.

## CI status

The Rust test has been committed, but a passing GitHub Actions run has not yet been independently confirmed for this commit. Do not treat the test as CI-passed until the workflow reports success.
