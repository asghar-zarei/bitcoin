# Bitcointalk latest-page review — 2026-12-01

Thread: https://bitcointalk.org/index.php?topic=1306983.13600
Reviewed page: posts #13601–#13610
Review date: 2026-12-01

## 1. No verified Puzzle #71 candidate in the reviewed page

The page contains claims about addresses sharing the visible prefix `1PWo3JeB9jrG`, alleged candidate ranges, and dust transactions. None of the displayed addresses is the exact target:

`1PWo3JeB9jrGwfHDNpdGK54CRas7fsVzXU`

A shared 10–12 character Base58 prefix is not a full HASH160 match. Several examples on the page are explicitly vanity-like or have different suffixes. They must not be treated as candidate solutions. A candidate is valid only if deriving its compressed public key and P2PKH address reproduces the complete target address (or all 20 bytes of HASH160).

## 2. Important transaction privacy correction

Posts #13607–#13609 discuss a browser WebGPU scanner that proposes private-mempool submission and sends an encrypted copy of a signed transaction to a developer as a backup.

A signed legacy P2PKH transaction contains the signature and the public key in its input script. Therefore, anyone who receives the fully signed raw transaction can extract the public key before the transaction is mined. Sending it through an encrypted/private channel can reduce public-mempool exposure, but it does not make the signed transaction safe to share with an untrusted intermediary. The forum objection in #13608 is technically correct on this point.

For an address-only puzzle, revealing the public key enables a much easier public-key discrete-log attack than the original address-only search. Do not send signed raw transactions, signatures, or private-key material to a third party before independently understanding the disclosure and trust model.

## 3. Claimed browser performance is unverified

The post reports 15.3 million keys/second on a GTX 1060 and compares it with other GPUs, but explicitly says the run has not been independently verified and asks for another data point. This is a user-reported benchmark, not an independently measured result and not evidence of key recovery.

Even a fast range scanner does not create a shortcut through the full 71-bit address-only keyspace. Performance figures should be benchmarked on identical code, hardware, driver, browser, and validation conditions.

## 4. Research claims remain non-reproducible

Posts #13605–#13606 describe broad pattern theories and many scripts, but provide no complete seed, derivation path, deterministic generator, exact mask transform, or reproducible multi-key validation. They are not actionable technical evidence as presented.

## Conclusion

The latest reviewed Bitcointalk page adds no verified #71 private key or source-wallet clue. It does contain one practical security lesson: a fully signed P2PKH transaction itself exposes the public key, even if transmitted privately. The lab continues to require exact full-address verification and does not treat prefix matches, dust, unverified benchmark claims, or speculative pattern narratives as evidence.
