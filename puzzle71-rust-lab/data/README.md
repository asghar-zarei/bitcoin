# Reference-key dataset

`reference_keys.csv` is intentionally a header-only template. No solved-puzzle keys have been invented or copied without a verifiable source.

Before a row is used in generator research:

1. Record the puzzle number and its published P2PKH address.
2. Record the candidate private key in 32-byte hexadecimal form (64 hex characters, no `0x`).
3. Independently derive the compressed public key, compressed WIF, and mainnet P2PKH address from that private key.
4. Require the derived address to equal the published address exactly.
5. Record a source URL and any caveats in the final columns.

Only rows that pass address verification may be used to score candidate deterministic-wallet or masking hypotheses. Puzzle 71's target is not a reference row and must never be treated as solved unless a candidate independently derives `1PWo3JeB9jrGwfHDNpdGK54CRas7fsVzXU`.
