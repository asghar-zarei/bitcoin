# Electrum 1.x compatibility assessment

Date: 2026-12-01

## Question

Does the creator's statement that the puzzle keys are consecutive outputs of a deterministic wallet identify legacy Electrum 1.x?

## Verified legacy behavior

The legacy Electrum keystore implementation documents the following behavior:

- An old seed is represented as hexadecimal text; the stretch routine hashes the ASCII-encoded hex seed for 100,000 rounds.
- The master public key is an uncompressed secp256k1 public key with the 0x04 prefix omitted in its stored representation.
- For address index i and change flag c, the sequence scalar is SHA256d(ASCII("i:c:") || mpk_bytes).
- The child private scalar is (master_scalar + sequence_scalar) mod secp256k1_order.
- The legacy child public key/address path is uncompressed.

Reference implementation: https://github.com/spesmilo/electrum/blob/master/electrum/keystore.py (Old_KeyStore, stretch_key, get_sequence, get_pubkey_from_mpk).

## What the puzzle reference data does and does not show

The repository's API-backed verifier checks 82 published solved puzzle private-key/address pairs. The current reference set is consistent with compressed P2PKH address derivation from the published puzzle scalars.

This is not, by itself, a contradiction with Electrum 1.x as an upstream source of the *pre-mask* deterministic sequence. A separate masking step could transform each source scalar into a puzzle scalar, after which the puzzle address could be generated using compressed public keys.

Conversely, if someone claims the puzzle addresses are direct, unmodified Electrum 1.x receiving addresses, the compressed-address convention is a mismatch and must be explained.

## Assessment

- Electrum 1.x is historically available by the puzzle funding date and has a deterministic sequential child-key mechanism.
- The creator's public phrase “consecutive keys from a deterministic wallet” is compatible at a broad level, but does not name Electrum.
- No creator-linked Electrum seed, old mnemonic, master public key (MPK), wallet file, or exact derivation index/path has been identified.
- The observed compressed puzzle addresses do not identify the upstream wallet family because the masking/re-derivation stage may change the output serialization.

Therefore Electrum 1.x remains a candidate family, not an established source. No seed search or Puzzle #71 candidate scan is justified by this evidence alone.

## Reopening criteria

A real Electrum test requires at least one source artifact tied to the creator/puzzle: an old seed or mnemonic, MPK, wallet backup, derivation export, or dated creator-authored code. Any proposed source must reproduce the known source sequence and then reproduce all 82 published puzzle scalar/address pairs under one fixed transform and indexing convention. Only after that should it be used to derive Puzzle #71.

## Security / handling

Do not commit seed phrases, private keys, WIFs, or wallet backups. Keep any genuine source material local and report only aggregate match counts and mismatch puzzle IDs.
