# Funding transaction evidence boundary

Date: 2026-12-01

## Primary on-chain facts

Puzzle funding transaction:
- TXID: 08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15
- Block 339085; 2015-01-15 18:07:14 UTC
- One input and 256 outputs
- Outputs form the exact ladder: output i (1-based) receives i × 100,000 satoshis
- Total outputs: 3,289,600,000 satoshis (32.896 BTC)
- Input spends vout 4 of funding transaction 9b11b90a212c27c982013bafe1d4a0730e01357245f0d074051a988e4bba1662, value 32.9 BTC, from 1Czoy8xtddvcGrEhUUCZDQ9QqdRfKh697F.
- That funding transaction was confirmed 2015-01-15 11:34:24 UTC, about 6.55 hours earlier.
- The funding address spend reveals a compressed public key for the *funding address*.

Sources:
- https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/FUNDING_PROVENANCE.md
- https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/TX_STRUCTURE_FINGERPRINT.md

## What the transaction proves

It proves the output ladder structure, date, one-hop funding outpoint, and that the funding UTXO was controlled by a key whose compressed public key was revealed when that funding address was spent.

It does **not** reveal the private keys or public keys for the 256 puzzle outputs. The compressed public key observed in the funding input belongs to the funding address, not to puzzle #71 or to the deterministic wallet sequence.

The 6.55-hour funding-to-puzzle interval is not evidence that the wallet seed was generated during that interval. The key material may have been generated earlier and held offline.

## Relevance to wallet-family hypotheses

The creator's 2017 statement says the puzzle keys are consecutive deterministic-wallet keys, masked to set difficulty. This is the only direct public statement about the source-generation process identified in this audit.

The 82 solved puzzle references match compressed P2PKH derivation after the puzzle scalar is known. Stock Electrum 1.x legacy receiving addresses use uncompressed public keys. Therefore:
- Direct, unmodified Electrum 1.x receiving addresses are inconsistent with the observed puzzle address encoding.
- Electrum 1.x could still be an upstream source of private scalars if the creator subsequently masked each scalar and generated the puzzle address from the masked scalar using compressed public keys.
- The transaction evidence does not distinguish Electrum from Armory, another deterministic wallet, or a custom generator.

## Practical conclusion

Do not use the funding timestamp, funding address pubkey, or the 2017 sweep transaction as a substitute for an MPK, seed, wallet backup, or derivation export. None of those on-chain facts identifies the deterministic-wallet root.

A source-family claim requires a creator-linked wallet artifact and a reproducible derivation that matches all known solved references under one fixed indexing and masking rule. No such artifact is currently identified. Puzzle #71 remains unsolved.
