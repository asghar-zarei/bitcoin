# Exact deterministic-generator comparison: external evidence review

Date: 2026-11-30
Target: Bitcoin Puzzle #71
Status: no seed, root, or #71 key recovered.

## Why this review was performed

The previous local notes proposed implementing and comparing Casascius C1/C2, Electrum 1.x, and Armory HD. A public research dossier by lutfiEmre already contains a differential audit, locked throwaway vectors, and an exact-generator Monte Carlo comparison. This note records what that work does and does not establish, so we do not repeat it or overstate its conclusions.

## Formula-level comparison

The external dossier reports these exact candidate constructions:

- Casascius C1: SHA256(passphrase || decimal(index)), index starts at 1.
- Casascius C2: SHA256(decimal(index) || "/" || passphrase || "/" || decimal(index) || "/BITCOIN"), index starts at 1.
- Electrum 1.x: stretched 128-bit hexadecimal seed; child scalar is master plus a SHA256d-derived sequence offset modulo curve order; receiving/change branch is part of the sequence input.
- Armory HD CKD: HMAC-SHA512(chaincode, uncompressed-parent-pubkey || BE32(index)); child scalar is IL multiplied by parent scalar modulo curve order. The tested M/0/0/i layout is a hypothesis, not a creator-confirmed path.

The dossier says its exact implementation vectors are locked. This is a report of the external dossier's result, not an independent rerun in this repository.

## Mask transforms actually compared

Two distinct candidate transforms were used:

- T_low: P[n] = 2^(n-1) | (K & (2^(n-1)-1))
- T_high: P[n] = 2^(n-1) | (K >> (256-(n-1)))

The often-mentioned T_mod = 2^(n-1) + (K mod 2^(n-1)) is mathematically identical to T_low and is not an independent third test.

Neither transform has been established as the creator's actual operation.

## Exact-generator Monte Carlo result

The external experiment used throwaway roots only, generated sequences for n=1..40, trained a nearest-centroid classifier on 24 samples per family and tested 12 per family, then repeated across 30 random seeds.

Canonical classifier labels:
- Casascius C1 with index i=n
- Electrum receiving chain with index i=n-1
- Armory with index i=n-1 and assumed M/0/0/i path

Reported holdout accuracy:
- T_low: mean 0.339, standard deviation 0.093, range 0.111–0.556
- T_high: mean 0.323, standard deviation 0.080, range 0.111–0.444
- Chance baseline: approximately 0.333

The scoped verdict is: NO_SEPARATION_DETECTED_UNDER_TESTED_TRANSFORMS_AND_FEATURES.

This does not prove that the families are universally indistinguishable. It only says the specified transforms, hand-built features, classifier, sequence length, and tested configurations did not reliably identify the family. C2, Electrum change branch, and alternate index settings were probes, not all classifier labels.

## Consequence for Puzzle 71

This comparison does not reveal the actual generator, seed, root, index mapping, or mask transform. It does not produce a justified candidate set for searching Puzzle 71. A blind passphrase/seed/root search would be unjustified and computationally unbounded.

The external dossier's research closure is explicitly pending new primary evidence. It lists meaningful reopening evidence such as a creator-linked wallet backup, MPK/xpub/root/chaincode, dated source code for the exact mask, an authenticated technical creator message, or an artifact tying a generator and seed material to puzzle addresses.

## Local repository limitation (updated 2026-12-01)

The committed `data/reference_keys.csv` still contains only puzzles 65–70. The lab now uses an ephemeral CI download of the public puzzle API to verify all 82 solved key/address pairs and calculate aggregate statistics; it does not persist the other private keys.

This API-backed verification is not an exact-generator model comparison. No Casascius, Electrum, Armory, BIP32, or other candidate source generator has yet been run against the 82 actual reference scalars in this repository. No claim is made here that the external Monte Carlo was rerun locally.

## Sources

- External differential audit: https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/GENERATOR_DIFFERENTIAL_AUDIT.md
- External exact-generator Monte Carlo: https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/EXACT_GENERATOR_MONTE_CARLO.md
- External generator census: https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/GENERATOR_CENSUS_PRE2015.md
- External reopen gate: https://github.com/lutfiEmre/bitcoin-puzzle-71-research/blob/main/REOPEN_GATE.md

## Final status

Puzzle #71 remains unsolved. No private key or seed has been found. The justified next task is archival search for new primary linkage evidence, not another generic generator simulation or brute-force scan.
