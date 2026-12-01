# Puzzle 71 Rust Research Lab

A small Axum service scaffold for reproducible Bitcoin Puzzle 71 research.

## Target

- Address: `1PWo3JeB9jrGwfHDNpdGK54CRas7fsVzXU`
- Private-key interval: `2^70 <= k < 2^71`
- The interval contains `2^70` candidates.
- The puzzle remains unsolved; this repository does not claim to have found its key.

## Run

From this directory:

```bash
cargo test --all-targets
cargo run --release -- range
cargo run --release -- derive <private-key-hex>
cargo run --release -- verify <private-key-hex>
cargo run --release -- serve
```

`derive` and `verify` use compressed secp256k1 public keys and mainnet P2PKH addresses. `verify` defaults to the Puzzle 71 target; it does not search for a key. Set `PORT` to override the server port (default 8080).

## Endpoints

- `/` service greeting
- `/health` health/status JSON
- `/target` target address and exact interval

## Important research constraints

The target address exposes HASH160 but not the public key. Do not claim that Pollard Kangaroo applies directly without a public key. Candidate-generator hypotheses must be tested against the published solved-puzzle reference keys before any candidate is considered credible. Never publish or report a private key unless its derived address has been independently verified against the target.

This is an API and address-validation scaffold, not a key-search engine. No brute-force operation is performed by the web server. The known-vector unit test checks private key 1 against its established compressed P2PKH address.

## Public solved-reference set

- `data/reference_addresses_solved_1_135.csv` contains 82 address-only references: puzzles 1–37, 39–70, and 75, 80, ..., 135. Puzzle 38 is excluded because it is the test pool; Puzzle 71 is unsolved.
- The CSV intentionally contains no private keys, WIFs, mnemonics, or seed material.
- A Rust unit test checks the expected puzzle-number sequence, unique addresses, mainnet P2PKH version byte, and Base58Check checksums.
- CI downloads the public solved-puzzle API response to an ephemeral runner and verifies all 82 published private-key/address pairs by deriving compressed P2PKH addresses. Key material is not committed or printed.
- CI runs [`scripts/reference_stats.py`](scripts/reference_stats.py) to calculate aggregate low-bit collisions, interval positions, and Hamming-distance diagnostics without emitting private keys.
- See [the complete public-reference audit](analysis/complete-public-reference-audit.md) and [the CI-recomputed statistics](analysis/full-reference-statistics-1-135.md).
