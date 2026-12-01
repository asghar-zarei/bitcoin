#!/usr/bin/env python3
"""Compare a locally supplied deterministic-wallet candidate against solved puzzles.

Candidate input is intentionally local-only and must never be committed:
{
  "source_keys": {
    "1": "<64 hex digits>",
    "2": "<64 hex digits>"
  }
}

Each value is the unmasked 256-bit source scalar for that puzzle index.
The program tests the two documented leading-bit mask hypotheses and prints
only aggregate match counts and puzzle IDs, never private-key material.
"""
import argparse
import hashlib
import json
import sys

ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
EXPECTED_IDS = list(range(1, 38)) + list(range(39, 71)) + list(range(75, 136, 5))


def decode_wif(value):
    number = 0
    for char in value:
        if char not in ALPHABET:
            raise ValueError("invalid Base58 character in API WIF")
        number = number * 58 + ALPHABET.index(char)
    raw = number.to_bytes((number.bit_length() + 7) // 8, "big")
    leading = len(value) - len(value.lstrip("1"))
    raw = b"\x00" * leading + raw
    if len(raw) != 38 or raw[0] != 0x80 or raw[33] != 0x01:
        raise ValueError("API WIF is not compressed mainnet format")
    checksum = hashlib.sha256(hashlib.sha256(raw[:34]).digest()).digest()[:4]
    if raw[34:] != checksum:
        raise ValueError("API WIF checksum mismatch")
    return int.from_bytes(raw[1:33], "big")


def parse_scalar(value, label):
    value = value.strip()
    if value.startswith("0x"):
        value = value[2:]
    if value and len(value) <= 64 and all(c in "0123456789abcdefABCDEF" for c in value):
        scalar = int(value, 16)
    else:
        try:
            scalar = decode_wif(value)
        except ValueError as exc:
            raise ValueError(f"{label}: expected 1-64 hex digits or compressed mainnet WIF ({exc})")
    if not 1 <= scalar < SECP256K1_N:
        raise ValueError(f"{label}: scalar is outside secp256k1 valid range")
    return scalar


def load_api_keys(path):
    with open(path, encoding="utf-8") as handle:
        records = json.load(handle)
    if not isinstance(records, list):
        raise ValueError("API JSON must be an array")
    result = {}
    for item in records:
        if not isinstance(item, dict):
            continue
        code = item.get("code")
        if not isinstance(code, int) or code not in EXPECTED_IDS:
            continue
        if code in result:
            raise ValueError(f"duplicate API record for puzzle {code}")
        key = item.get("privateKey")
        if not isinstance(key, str):
            raise ValueError(f"API record for puzzle {code} has no privateKey")
        result[code] = parse_scalar(key, f"API puzzle {code}")
    missing = sorted(set(EXPECTED_IDS) - set(result))
    if missing:
        raise ValueError(f"API is missing solved puzzle IDs: {missing}")
    return result


def apply_transform(source, puzzle, mode):
    width = puzzle - 1
    high_bit = 1 << width
    if mode == "low":
        return high_bit | (source & (high_bit - 1))
    if mode == "high":
        return high_bit | (source >> (256 - width) if width else 0)
    raise ValueError(f"unknown transform: {mode}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--api", required=True, help="fresh puzzle-all.json downloaded from the public API")
    parser.add_argument("--candidate", required=True, help="LOCAL JSON candidate source-key map; do not commit it")
    args = parser.parse_args()

    try:
        actual = load_api_keys(args.api)
        with open(args.candidate, encoding="utf-8") as handle:
            candidate_doc = json.load(handle)
        source_map = candidate_doc.get("source_keys") if isinstance(candidate_doc, dict) else None
        if not isinstance(source_map, dict):
            raise ValueError("candidate JSON must contain a source_keys object")
        expected_string_ids = {str(p) for p in EXPECTED_IDS}
        candidate_string_ids = set(source_map)
        if candidate_string_ids != expected_string_ids:
            missing = sorted(expected_string_ids - candidate_string_ids, key=int)
            extra = sorted(candidate_string_ids - expected_string_ids)
            raise ValueError(f"candidate IDs must exactly match solved references; missing={missing}, extra={extra}")
        source = {p: parse_scalar(source_map[str(p)], f"candidate puzzle {p}") for p in EXPECTED_IDS}

        for mode in ("low", "high"):
            mismatches = []
            for puzzle in EXPECTED_IDS:
                predicted = apply_transform(source[puzzle], puzzle, mode)
                if predicted != actual[puzzle]:
                    mismatches.append(puzzle)
            print(f"transform={mode} exact_matches={len(EXPECTED_IDS)-len(mismatches)}/{len(EXPECTED_IDS)}")
            print("mismatch_ids=" + (",".join(map(str, mismatches)) if mismatches else "none"))
        print("private_key_material_emitted=false")
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        print(f"audit_error={exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
