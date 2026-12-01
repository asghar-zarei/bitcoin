# Bitcointalk discussion audit — July 2026 posts

Date reviewed: 2026-12-01
Thread: https://bitcointalk.org/index.php?topic=1306983
Scope: recent public discussion around Bitcoin Puzzle #71, especially posts #13541–#13610.
Status: no reproducible new key-recovery evidence identified in the reviewed posts.

## 1. A statistical claim contradicted by the verified 82-key data

Post #13541 (July 22, 2026) says the 82 solved keys were never found beyond 50% of their puzzle interval and suggests this could reduce the search range.

The claim is contradicted by the CI-recomputed reference statistics in this repository:
- 81 non-singleton intervals have mean normalized position 0.51559273.
- The maximum normalized position is 0.97801048.
- The decile counts are 5,7,7,10,10,6,14,9,6,7.

Therefore the solved references are not confined to the lower half of their intervals. This proposed 50% range filter must not be used for Puzzle 71.

Source post: https://bitcointalk.org/index.php?topic=1306983.13540

## 2. Claimed 11% search progress is not auditable

The same post estimates approximately 11% community progress by combining claims from Telegram, Discord, Reddit, and Bitcointalk. It provides no complete covered-range ledger, duplicate accounting, proof-of-work manifest, or independently checkable denominator. Treat this as an unverified community estimate, not measured keyspace coverage.

## 3. Prefix collisions and dust transactions are not key evidence

Posts #13543 and #13552–#13555 discuss addresses sharing a short Base58 prefix and dust transactions. A short visible address prefix or a four-byte HASH160 prefix is not the full 20-byte target HASH160 and cannot establish a private-key match.

A valid candidate must reproduce the complete target P2PKH address:
`1PWo3JeB9jrGwfHDNpdGK54CRas7fsVzXU`
or equivalently the complete HASH160:
`f6f5431d25bbf7b12e8add9af5e3475c44a0a5b8`.

The discussed look-alike addresses and dust activity do not provide a verified #71 key.

## 4. Pattern claims without reproducible derivation

Posts #13556–#13557 and #13605 contain claims about discovering a sequence, prefix distributions, BIP39, binary arithmetic, and other patterns, but the reviewed messages do not provide a complete derivation, a testable seed/path/transform, or multi-reference matches. They are leads only if accompanied by reproducible code and exact checks against known solved keys.

## 5. GPU and browser-tool claims

Posts #13545–#13549 discuss vanity-search modifications and reported GPU rates. These claims concern search implementation and address-string filtering, not evidence that a candidate matches the complete Puzzle #71 HASH160. No independently reproducible #71 recovery is presented in the reviewed exchange.

Post #13607 describes a browser-based solver with a stated 6 BTC developer payout and a private-transaction submission flow. This is a third-party service claim, not proof of key recovery. Do not enter seed phrases, private keys, or wallet credentials into such services. Any reward split, custody, signing, or transaction-submission design requires independent review before use.

## Conclusion

The reviewed forum discussion adds no verified source-wallet seed, root key, chain code, MPK/xpub, exact mask transform, or Puzzle #71 private key.

One actionable correction is clear: the proposed “all 82 keys are below the midpoint” filter is false on the full verified reference set. The current evidence still supports using only exact full-address verification and refusing prefix-only or unsubstantiated pattern claims.

This review is a classification of public forum statements, not an endorsement of their accuracy.
