# Extended reference check: puzzles 75 and 85

Source checked: https://btcpuzzle.info/puzzles (current puzzle-list page).

The page publishes these solved entries:
- Puzzle 75: address 1J36UjUByGroXcCvmj13U6uwaVv9caEeAt; private scalar shown as 0x4C5CE114686A1336E07.
- Puzzle 85: address 1Kh22PvXERd2xpTQk3ur6pPEqFeckCJfAr; private scalar shown as 0x11720C4F018D51B8CEBBA8; compressed WIF shown on the page.

Arithmetic interval positions, using (k - 2^(n-1)) / 2^(n-1):
- Puzzle 75: 19.3168897562%.
- Puzzle 85: 9.0343769662%.

These two positions add more examples but do not establish a deterministic-wallet or PRNG pattern. Puzzle 80 was not added: the retrieved page excerpt did not provide a complete, unambiguous solved-key record for it.

The repository's current CSV and Rust test suite were not changed in this step. The earlier attempt to update them was blocked, so do not treat these entries as CI-validated in the project.

Puzzle 71 remains unsolved.
