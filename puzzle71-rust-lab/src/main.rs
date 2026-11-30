use std::{env, process};

use axum::{routing::get, Json, Router};
use bs58;
use ripemd::Ripemd160;
use secp256k1::{PublicKey, Secp256k1, SecretKey};
use serde_json::{json, Value};
use sha2::{Digest, Sha256};
use tokio::net::TcpListener;

const TARGET_ADDRESS: &str = "1PWo3JeB9jrGwfHDNpdGK54CRas7fsVzXU";
const RANGE_START: u128 = 1u128 << 70;
const RANGE_END_EXCLUSIVE: u128 = 1u128 << 71;

fn decode_hex(s: &str) -> Result<Vec<u8>, String> {
    let raw = s.trim_start_matches("0x");
    if raw.is_empty() || raw.len() > 64 {
        return Err("private key must contain 1 to 64 hex digits".into());
    }
    if !raw.bytes().all(|b| b.is_ascii_hexdigit()) {
        return Err("private key contains non-hex characters".into());
    }
    let normalized = format!("{:0>64}", raw);
    (0..64).step_by(2).map(|i| {
        u8::from_str_radix(&normalized[i..i+2], 16)
            .map_err(|_| format!("invalid hex at byte {i}"))
    }).collect()
}

fn address_from_secret(hex_key: &str) -> Result<String, String> {
    let bytes = decode_hex(hex_key)?;
    let secret = SecretKey::from_slice(&bytes).map_err(|e| format!("invalid secp256k1 secret: {e}"))?;
    let secp = Secp256k1::new();
    let public = PublicKey::from_secret_key(&secp, &secret);
    let sha = Sha256::digest(public.serialize());
    let hash160 = Ripemd160::digest(sha);
    let mut payload = Vec::with_capacity(25);
    payload.push(0x00);
    payload.extend_from_slice(&hash160);
    let checksum = Sha256::digest(Sha256::digest(&payload));
    payload.extend_from_slice(&checksum[..4]);
    Ok(bs58::encode(payload).into_string())
}

fn compressed_wif_from_secret(hex_key: &str) -> Result<String, String> {
    let secret = decode_hex(hex_key)?;
    SecretKey::from_slice(&secret).map_err(|e| format!("invalid secp256k1 secret: {e}"))?;
    let mut payload = Vec::with_capacity(38);
    payload.push(0x80);
    payload.extend_from_slice(&secret);
    payload.push(0x01);
    let checksum = Sha256::digest(Sha256::digest(&payload));
    payload.extend_from_slice(&checksum[..4]);
    Ok(bs58::encode(payload).into_string())
}

async fn health() -> Json<Value> {
    Json(json!({"status":"ok","project":"puzzle71-rust-lab"}))
}

async fn target() -> Json<Value> {
    Json(json!({
        "puzzle":71,
        "address":TARGET_ADDRESS,
        "range_start_hex":format!("{RANGE_START:018x}"),
        "range_end_exclusive_hex":format!("{RANGE_END_EXCLUSIVE:018x}"),
        "candidate_count":(RANGE_END_EXCLUSIVE-RANGE_START).to_string(),
        "status":"unsolved"
    }))
}

fn cli() {
    let args: Vec<String> = env::args().collect();
    match args.get(1).map(String::as_str) {
        Some("derive") | Some("verify") => {
            let Some(key) = args.get(2) else {
                eprintln!("Usage: puzzle71-rust-lab derive <private-key-hex> | verify <private-key-hex> [expected-address]");
                process::exit(2);
            };
            match address_from_secret(key) {
                Ok(address) => {
                    println!("address={address}");
                    if args[1] == "verify" {
                        let expected = args.get(3).map(String::as_str).unwrap_or(TARGET_ADDRESS);
                        println!("expected={expected}");
                        println!("match={}", address == expected);
                    }
                }
                Err(e) => { eprintln!("error: {e}"); process::exit(1); }
            }
        }
        Some("range") => {
            println!("target={TARGET_ADDRESS}");
            println!("start_decimal={RANGE_START}");
            println!("end_exclusive_decimal={RANGE_END_EXCLUSIVE}");
            println!("candidate_count={}", RANGE_END_EXCLUSIVE-RANGE_START);
        }
        _ => eprintln!("Commands: serve (default), range, derive <hex>, verify <hex> [address]"),
    }
}

#[tokio::main]
async fn main() {
    if env::args().len() > 1 {
        let cmd = env::args().nth(1).unwrap();
        if cmd != "serve" { cli(); return; }
    }
    let port = env::var("PORT").unwrap_or_else(|_| "8080".to_string());
    let app = Router::new()
        .route("/", get(|| async { "Puzzle 71 research service" }))
        .route("/health", get(health))
        .route("/target", get(target));
    let listener = TcpListener::bind(format!("0.0.0.0:{port}")).await.expect("failed to bind listener");
    axum::serve(listener, app).await.expect("server error");
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn compressed_p2pkh_known_vector_private_key_one() {
        assert_eq!(
            address_from_secret("1").unwrap(),
            "1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH"
        );
    }

    #[test]
    fn puzzle_71_interval_has_exactly_seventy_bits() {
        assert_eq!(RANGE_END_EXCLUSIVE - RANGE_START, 1u128 << 70);
    }

    #[test]
    fn published_reference_keys_derive_their_listed_addresses() {
        let data = include_str!("../data/reference_keys.csv");
        let mut checked = 0usize;
        for (line_no, line) in data.lines().enumerate().skip(1) {
            if line.trim().is_empty() { continue; }
            let fields: Vec<&str> = line.split(',').collect();
            assert_eq!(fields.len(), 7, "malformed CSV at line {}", line_no + 1);
            let puzzle = fields[0];
            let expected_address = fields[1];
            let private_key = fields[2];
            let derived = address_from_secret(private_key)
                .unwrap_or_else(|e| panic!("puzzle {puzzle} has invalid key: {e}"));
            assert_eq!(derived, expected_address, "address mismatch for puzzle {puzzle}");
            let derived_wif = compressed_wif_from_secret(private_key)
                .unwrap_or_else(|e| panic!("puzzle {puzzle} has invalid WIF input: {e}"));
            assert_eq!(derived_wif, fields[4], "compressed WIF mismatch for puzzle {puzzle}");
            checked += 1;
        }
        assert_eq!(checked, 6, "expected six reference rows");
    }
    #[test]
    fn address_only_reference_set_has_expected_ids_and_valid_base58check() {
        let data = include_str!("../data/reference_addresses_solved_1_135.csv");
        let mut puzzle_ids = Vec::<u16>::new();
        let mut seen_addresses = std::collections::HashSet::<String>::new();

        for (line_no, line) in data.lines().enumerate().skip(1) {
            if line.trim().is_empty() { continue; }
            let fields: Vec<&str> = line.split(',').collect();
            assert_eq!(fields.len(), 4, "malformed address CSV at line {}", line_no + 1);
            let puzzle: u16 = fields[0].parse()
                .unwrap_or_else(|_| panic!("invalid puzzle number at line {}", line_no + 1));
            let address = fields[1];
            let decoded = bs58::decode(address).into_vec()
                .unwrap_or_else(|e| panic!("invalid Base58 address for puzzle {puzzle}: {e}"));
            assert_eq!(decoded.len(), 25, "wrong decoded address length for puzzle {puzzle}");
            assert_eq!(decoded[0], 0x00, "expected mainnet P2PKH version for puzzle {puzzle}");
            let checksum = Sha256::digest(Sha256::digest(&decoded[..21]));
            assert_eq!(&decoded[21..], &checksum[..4], "Base58Check checksum mismatch for puzzle {puzzle}");
            assert!(seen_addresses.insert(address.to_string()), "duplicate address for puzzle {puzzle}");
            puzzle_ids.push(puzzle);
        }

        let expected_ids: Vec<u16> = (1..=37)
            .chain(39..=70)
            .chain((75..=135).step_by(5))
            .collect();
        assert_eq!(puzzle_ids, expected_ids, "reference puzzle IDs are incomplete, duplicated, or out of order");
        assert_eq!(puzzle_ids.len(), 82, "expected 82 solved public address references");
    }
}
