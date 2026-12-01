# BitcoinTalk candidate audit: BIP32 masked-key partial matches

Date: 2026-11-30
Scope: public BitcoinTalk posts about Puzzle 70/71 candidate derivations.
Status: no Puzzle 71 private key or creator-linked seed recovered.

## Executive finding

Several forum posts derive BIP32/BIP44 child keys from candidate mnemonics, mask the derived scalar into a puzzle interval, and report "Determine" addresses or partial HASH160 matches. The examples inspected do not solve Puzzle 70 or Puzzle 71.

The target Puzzle 71 address is:

`1PWo3JeB9jrGwfHDNpdGK54CRas7fsVzXU`

Its HASH160 is:

`f6f5431d25bbf7b12e8add9af5e3475c44a0a5b8`

One forum result reports a candidate address whose HASH160 begins with `f6f5431d`, but the remaining 16 bytes differ. This is only a 32-bit prefix collision, not a valid address match. The reported candidate address is not the target address.

## Why these partial hits are expected

A uniformly random HASH160 has probability (2^{-32}) of matching a specified 32-bit prefix. At roughly one billion candidates per second, partial 32-bit prefix hits can appear quickly. They are useful as a scanner throughput demonstration, but they do not establish that the candidate mnemonic, derivation path, or mask transform is related to the puzzle creator.

A valid solution requires all 160 HASH160 bits to match, followed by exact Base58Check address equality. A match of a few leading bytes must never be reported as a solved puzzle.

## What the inspected posts show

- BitcoinTalk search result `turn226455search0` reports a BIP44-derived candidate for Puzzle 71 and labels a different address as "Puz71 Determine". The displayed candidate address is not the published target.
- BitcoinTalk search result `turn226455search1` shows several candidate addresses and partial HASH160 prefixes. The candidate outputs are not equal to the published Puzzle 71 address.
- The forum post's reported scan speed and partial-hit counts are self-reported; they are not independently benchmarked here.
- The creator's historical statement says the puzzle keys are consecutive keys from a deterministic wallet, masked with leading zeros to set difficulty. This does not identify BIP39, BIP44, a particular mnemonic, or a specific derivation path.

## Reproducible validation rule

For any future candidate:
1. Derive the exact 32-byte scalar according to the claimed wallet path.
2. Apply the explicitly stated puzzle mask/transform.
3. Derive the compressed secp256k1 public key.
4. Compute SHA256 then RIPEMD160.
5. Require all 20 HASH160 bytes to equal the target.
6. Encode P2PKH Base58Check and require exact address equality.
7. For a generator hypothesis, require exact matches against multiple known solved puzzles before testing Puzzle 71.

Do not publish candidate mnemonics or private scalars in the research report.

## Consequence for our research

The forum's partial-prefix hits are not evidence that the candidate BIP39 phrases are the creator's wallet seed. They do not reduce the Puzzle 71 keyspace. We should not spend time extending those specific phrase guesses without primary evidence linking them to the creator.

The next useful work remains:
- complete and independently validate the public solved-reference dataset;
- audit any claimed transform against all reference keys;
- search for primary historical evidence linking a generator, seed/root, and index path to the creator.

## Sources

- BitcoinTalk Puzzle thread, candidate BIP44 derivation and partial-hit report: https://bitcointalk.org/index.php?topic=1306983.12200
- BitcoinTalk Puzzle thread, second candidate/partial-hit report: https://bitcointalk.org/index.php?topic=1306983.msg66196107
- BitcoinTalk Puzzle thread, creator statement on consecutive deterministic-wallet keys and leading-zero mask: https://bitcointalk.org/index.php?topic=1306983.3840

No candidate key or seed is claimed. Puzzle 71 remains unsolved.
