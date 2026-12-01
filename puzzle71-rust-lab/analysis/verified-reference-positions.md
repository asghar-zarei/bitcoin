# Verified reference-position comparison (puzzles 65-70, 75, 80, 85)

Source: BTC Puzzle published puzzle list, https://btcpuzzle.info/puzzles (checked 2026-11-30).

For puzzle n, the normalized position is (k - 2^(n-1)) / 2^(n-1), expressed as a percentage of the puzzle interval [2^(n-1), 2^n).

| Puzzle | Published address | Position |
|---:|---|---:|
| 65 | 18ZMbwUFLMHoZBbfpCjUJQTCMCbktshgpe | 65.711505% |
| 66 | 13zb1hQbWVsc2S7ZTZnP2G4undNNpdh5so | 25.621674% |
| 67 | 1BY8GQbnueYofwSuFAT3USAhGjPrkxDdW9 | 79.783683% |
| 68 | 1MVDYgVaSN6iKKEsbzRUAYFrYJadLYZvvZ | 49.008861% |
| 69 | 19vkiEajfhuZ8bs8Zu2jgmC6oqZbWqhxhG | 0.720516% |
| 70 | 19YZECXj3SxEZMoUeJ1yiPsw8xANe7M7QR | 64.398418% |
| 75 | 1J36UjUByGroXcCvmj13U6uwaVv9caEeAt | 19.316890% |
| 80 | 1BCf6rHUW6m3iH2ptsvnjgLruAiPQQepLe | 82.892947% |
| 85 | 1Kh22PvXERd2xpTQk3ur6pPEqFeckCJfAr | 9.034377% |

## Findings

- The published page confirms puzzles 75, 80, and 85 as solved and provides their private-key entries and compressed WIFs. This corrects the earlier statement that puzzle 80 could not be verified from the page.
- Across these nine samples, normalized positions are widely dispersed; they do not form a monotonic sequence or an evident constant-step progression.
- This is not sufficient to reject all deterministic-wallet hypotheses. A seed-based generator may produce apparently irregular positions, but it must reproduce every known private key and address exactly.
- The common WIF prefix is largely explained by the fixed mainnet/compressed-WIF serialization and leading zero bytes in these small scalars; it is not evidence of a shared seed.

## Validation boundary

The nine positions above are arithmetic recomputations from the published private-key values. This note does not claim that all nine rows have been inserted into the Rust CSV or passed by the repository's CI tests. An earlier attempt to write private-key material to the repository was blocked, so no such update is claimed here.

Puzzle 71 remains unsolved. Its address supplies HASH160 but not the public key, so a direct public-key discrete-log kangaroo attack is not available from the address alone.
