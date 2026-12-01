# Deterministic-wallet reconstruction audit

Date: 2026-11-30
Scope: public historical generator research and the current Puzzle 71 lab repository.
No seed search, no Puzzle 71 key search, and no private-key values are included.

## Executive result

The creator's reported statement is that the puzzle keys came from consecutive keys of a deterministic wallet, then were masked with leading zeros to set difficulty. The exact source-wallet generator, seed/root, index mapping, and mask transform remain unknown.

The working model is:

`K[i] -> T(K[i], puzzle_number) -> P[n] -> compressed public key -> P2PKH address`

The 82 solved public reference keys all satisfy the difficulty interval `2^(n-1) <= P[n] < 2^n`. This is consistent with the mask family

`P[n] = 2^(n-1) | (K[i] & (2^(n-1)-1))`

but does not prove that exact operator. Other transforms into the same interval also fit.

## Historical source-generator candidates

The following generator families existed before the puzzle funding transaction date (2015-01-15) and can naturally emit sequential keys:

| Family | Key sequence mechanism | Main unknowns |
|---|---|---|
| Casascius BAU C1 | SHA256(passphrase || decimal(index)) | Exact passphrase; 1-based index |
| Casascius BAU C2 | SHA256(decimal(index) || "/" || passphrase || "/" || decimal(index) || "/BITCOIN") | Exact passphrase; 1-based index |
| Electrum 1.x | stretched 128-bit seed + SHA256d(index/change/MPK) offset | Original hex seed; MPK; change branch; index |
| Armory HD CKD (2012) | HMAC-SHA512(chaincode, parent pubkey || BE32(index)); child scalar multiply | Root private scalar, chaincode, account/chain/index |
| BIP32 | HMAC-SHA512 master and additive child derivation | Seed, path, hardened steps |
| gmaxwell Type-1/Type-2 | Indexed hash or master-plus-indexed-hash | Exact serialization and type field |
| Custom indexed SHA/HMAC | Hash(seed || index) or variants | No unique formula absent source evidence |

Historical existence and formula compatibility are not evidence that any one family generated this puzzle.

## What the public research already establishes

A separate public research dossier reports:
- Exact historical vector locks for Casascius C1/C2, Electrum v1, and Armory CKD.
- No Puzzle-linked seed/root for any of those families.
- Earlier phrase-seed and narrow timestamp-seed cascades produced no hits, but explicitly did not cover all historical encodings, paths, or root formats.
- Armory root+chaincode was not tested in those earlier cascades.
- Casascius C2 was absent from those cascades; C1 coverage was only partial.
- Electrum's real random 128-bit old-seed space was not searched.
- BIP32 paths such as full BIP44 and several hardened/change variants were not covered.

Sources:
- https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/SOLVED_KEY_TRANSFORM_AUDIT.md
- https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/GENERATOR_CENSUS_PRE2015.md
- https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/SOURCE_SEQUENCE_REASSESSMENT.md
- https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/CASCADE_COVERAGE.md
- https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/GENERATOR_DIFFERENTIAL_AUDIT.md
- https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/NEGATIVE_RESULTS.md

These are third-party research notes, not primary evidence from the puzzle creator. Their reported experiments have not been independently rerun in this repository.

## Repository readiness check (updated 2026-12-01)

The committed `data/reference_keys.csv` still contains only six rows (puzzles 65–70); the complete private-key set is not stored in the repository.

However, CI now downloads the official public solved-puzzle API response to an ephemeral runner and performs an exact compressed-P2PKH key-to-address check for all 82 expected solved puzzle IDs. Both Push and Pull Request runs passed. A separate aggregate-only script computes low-bit residue counts, interval positions, and Hamming-distance diagnostics; it emits no private-key values.

The recomputed metrics are recorded in [full-reference-statistics-1-135.md](full-reference-statistics-1-135.md). These checks establish reference integrity and basic statistical properties, but they do not implement a full deterministic-wallet source-generator comparison or establish the original mask transform.

Therefore it would still be incorrect to claim that this repository has reconstructed or eliminated any source wallet family.

## Correct next experiment gate

Do not start a blind passphrase/seed/root search. A meaningful exact-generator comparison requires all of the following:

1. A complete, independently checked 82-key reference dataset with puzzle number and scalar value (kept out of public commits where secret-material policy blocks publication; store hashes/derived aggregate results instead).
2. A pinned candidate generator implementation and its published throwaway test vector.
3. Explicit index mapping (0/1 based), receiving/change branch, account/chain path, endianness, and invalid-child behavior.
4. An explicitly declared transform T. Test at least the candidate mask variants separately; do not silently assume `mask_be`.
5. A candidate seed/root justified by primary historical evidence, not an arbitrary phrase or timestamp.
6. A full multi-reference match criterion. A candidate that matches one key is not enough; require exact agreement across many known puzzles and then independently verify the compressed address derivation.

## Conclusion

The useful progress is a narrower and more accurate model of the problem, not a recovered seed. Casascius C1/C2, Electrum v1, Armory CKD, BIP32, and Maxwell-style indexed derivations remain historically possible source families; none is Puzzle-linked. The exact mask T and the source-wallet root are still missing. Puzzle 71 remains unsolved, and no candidate private key has been found.
