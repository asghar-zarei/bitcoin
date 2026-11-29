# Puzzle 71 Rust Research Lab

A small Axum service scaffold for reproducible Bitcoin Puzzle 71 research.

## Target

- Address: `1PWo3JeB9jrGwfHDNpdGK54CRas7fsVzXU`
- Private-key interval: `2^70 <= k < 2^71`
- The interval contains `2^70` candidates.
- The puzzle remains unsolved; this repository does not claim to have found its key.

## Run

```bash
cargo run --release
```

Set `PORT` to override the default port (8080).

## Endpoints

- `/` service greeting
- `/health` health/status JSON
- `/target` target address and exact interval

## Important research constraints

The target address exposes HASH160 but not the public key. Do not claim that Pollard Kangaroo applies directly without a public key. Candidate-generator hypotheses must be tested against the published solved-puzzle reference keys before any candidate is considered credible. Never publish or report a private key unless its derived address has been independently verified against the target.

This is an API scaffold, not a key-search engine. No brute-force operation is performed by the web server.
