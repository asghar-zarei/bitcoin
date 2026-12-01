# Funding-origin review: Puzzle #71

Date: 2026-11-30
Target: Bitcoin Puzzle #71
Status: no creator identity, seed, root, or #71 key recovered.

## Question

Does the immediate funding path reveal that the puzzle creator controlled the upstream wallet, or does it look like a high-volume service wallet?

## Verified transaction path

The puzzle transaction `08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15` was mined on 2015-01-15 at 18:07:14 UTC. It has one input and 256 outputs, totaling 32.896 BTC.

Its sole input spends 32.9 BTC from `1Czoy8xtddvcGrEhUUCZDQ9QqdRfKh697F`. That output was created earlier the same day, 2015-01-15 11:34:24 UTC, by transaction `9b11b90a212c27c982013bafe1d4a0730e01357245f0d074051a988e4bba1662`, a 181.8799 BTC input from `173ujrhEVGqaZvPHXLqwXiSmPVMo225cqT`.

The time between the funding transaction and puzzle transaction is 23,570 seconds (about 6 hours 33 minutes), across 40 blocks.

## New observation about the upstream address

Public explorer results report that `173ujrhEVGqaZvPHXLqwXiSmPVMo225cqT` has processed roughly 1.12 million BTC across more than 10,000 transactions, with first activity reported around 2015-01-10. This is inconsistent with treating it as an obviously dedicated, one-off puzzle wallet. It is compatible with a high-volume service or exchange-associated wallet, but volume alone does not establish ownership or service identity.

A separate 100 BTC output in the same funding transaction went to `3NTKgoHrYuktTXczxYfhLifTzfuNKcEc9B`. The external funding-sibling dossier reports that WalletExplorer attributes that *separate P2SH output* to Bitstamp and documents a later 2-of-3 multisig consolidation. This is not proof that the upstream input address itself belongs to Bitstamp, nor that the puzzle creator was a Bitstamp customer or employee.

## What this changes

- The immediate funding chain is now better characterized as a high-volume upstream source feeding a same-day staging transaction, then the 256-output puzzle transaction.
- It weakens any assumption that the first funding address is necessarily the creator's personal wallet.
- It does not reveal the private-key generator, seed, root, derivation path, mask transform, or the identity of the puzzle creator.
- No timestamp-to-seed inference is justified: the coin's creation time only bounds when that funding UTXO existed, not when puzzle keys were generated offline.

## Evidence limitations

- Search results and explorer labels are secondary attribution evidence, not cryptographic proof of common ownership.
- The 1.12-million-BTC figure and first-seen date are reported by public explorer/indexing services; they have not been independently recomputed from a full node in this repository.
- No indexed, non-explorer forum/gist/paste mention linking the upstream address to the creator was found in this pass.
- This is not Grade A or strong Grade B linkage evidence and does not reopen a #71 key search.

## Sources

- Puzzle transaction: https://www.blockchain.com/explorer/transactions/btc/08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15
- Funding transaction: https://mempool.space/tx/9b11b90a212c27c982013bafe1d4a0730e01357245f0d074051a988e4bba1662
- Upstream address activity: https://btc.tokenview.io/en/address/173ujrhEVGqaZvPHXLqwXiSmPVMo225cqT
- Funding sibling dossier (Bitstamp attribution applies to a separate 100 BTC output): https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/FUNDING_SIBLING_CLUSTER.md
- Creator/linkage archive status: https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/CREATOR_ARCHIVE.md

## Final status

Puzzle #71 remains unsolved. No seed, root, or private key was found. The funding-origin review adds context but no justified candidate set. Continue only if new primary evidence ties the upstream wallet, a wallet backup/root/MPK, or exact mask code to the puzzle creator.
