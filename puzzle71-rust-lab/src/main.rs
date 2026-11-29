use std::env;

use axum::{routing::get, Json, Router};
use serde_json::{json, Value};
use tokio::net::TcpListener;

async fn health() -> Json<Value> {
    Json(json!({
        "status": "ok",
        "project": "puzzle71-rust-lab",
        "purpose": "research harness; no private-key search is performed by this server"
    }))
}

async fn target() -> Json<Value> {
    Json(json!({
        "puzzle": 71,
        "address": "1PWo3JeB9jrGwfHDNpdGK54CRas7fsVzXU",
        "range_start_hex": "400000000000000000",
        "range_end_hex_exclusive": "800000000000000000",
        "range_bits": 70,
        "status": "unsolved"
    }))
}

#[tokio::main]
async fn main() {
    let port = env::var("PORT").unwrap_or_else(|_| "8080".to_string());
    let app = Router::new()
        .route("/", get(|| async { "Puzzle 71 research service" }))
        .route("/health", get(health))
        .route("/target", get(target));

    let listener = TcpListener::bind(format!("0.0.0.0:{port}"))
        .await
        .expect("failed to bind listener");

    axum::serve(listener, app)
        .await
        .expect("server error");
}
