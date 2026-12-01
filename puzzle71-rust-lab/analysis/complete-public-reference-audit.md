# Complete public address-only reference audit

Date: 2026-11-30
Branch: `puzzle71-rust-lab`

## Dataset

File: `data/reference_addresses_solved_1_135.csv`

The file contains 82 public address records:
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
- A Rust unit test checks the CSV schema, expected puzzle-number sequence, unique addresses, mainnet P2PKH version, and Base58Check checksums.
- The separate `reference_keys.csv` currently contains six key/address/WIF records, for puzzles 65–70. The Rust test derives each compressed P2PKH address and compressed WIF and compares them with the listed values.

## CI verification

Initial Rust checks passed in GitHub Actions run #65:
- Run: https://github.com/asghar-zarei/bitcoin/actions/runs/46352373481
- Commit: `e907ea15d2896dd6e740be470d5ea8f3c9a3794a`
- `cargo test --all-targets`: success.

The stronger API-backed verification was then added and passed in both Push and Pull Request workflows:
- Push run: https://github.com/asghar-zarei/bitcoin/actions/runs/46624874487
- Pull Request run: https://github.com/asghar-zarei/bitcoin/actions/runs/46624887380
- Commit: `b8889fdf7b3d2dbeae55784e0b3d4febaecbfe0c`
- Steps `Fetch public solved-puzzle records`, `Verify all published solved key/address pairs without storing keys`, and `cargo test --all-targets`: all completed with conclusion `success`.

The API-backed verifier checks the 82 expected solved puzzle IDs (1–37, 39–70, and 75, 80, ..., 135). For each record it reads the published private key in HEX or compressed mainnet WIF form, derives the compressed P2PKH address, and requires an exact match with `targetWalletAddress`. It fails on missing/duplicate expected records, absent private keys or addresses, invalid WIF checksums, invalid secret scalars, or address mismatches. The workflow downloads the public API response to the ephemeral runner filesystem; the private-key values are not committed to the repository or written into the audit report.

Thus, at commit `b8889fdf`, CI successfully verified all 82 published key-to-address pairs and passed the Rust test suite. This is stronger than the address-only Base58Check test and supersedes the earlier limitation that only six key/address pairs were checked locally.

## Source

The records are transcribed from the public BTC Puzzle list:
https://btcpuzzle.info/puzzles

The site's API documentation describes public puzzle-data endpoints and confirms that the puzzle list includes completed puzzles. The detailed puzzle list identifies #71 as still being scanned and identifies #38 as the test pool.

## What this does and does not prove

A valid Base58Check checksum proves that each string is a well-formed address; it does not independently prove that the address belongs to the stated puzzle number or that a private key has been correctly recovered. The puzzle-number/address mapping is sourced from the published list.

The key-to-address and WIF derivation checks currently cover only six rows (puzzles 65–70), not all 82. The remaining 76 records have public addresses only. The 82-address dataset does not reveal the original deterministic-wallet seed, root key, chain code, derivation path, or mask transform. It does not reduce the 2^70 candidate space for Puzzle 71.
