"""Module 03: Proof-of-Work (PoW) Mining & Difficulty Simulator.

Demonstrates:
    - Nonce search until SHA-256(header + nonce) meets a leading-zero target
    - How increasing difficulty multiplies expected mining attempts (16^d)
    - Fast O(1) verification compared to expensive mining work

Run standalone:
    python modules/03-consensus/pow_simulator.py
"""

from __future__ import annotations

import hashlib
import time
from dataclasses import dataclass


@dataclass(frozen=True)
class MiningResult:
    """Summary of a single Proof-of-Work mining run."""

    block_data: str
    previous_hash: str
    difficulty: int
    nonce: int
    block_hash: str
    attempts: int
    elapsed_ms: float


def compute_candidate_hash(block_data: str, previous_hash: str, nonce: int) -> str:
    """Return the SHA-256 hex digest for a candidate block header and nonce."""
    payload = f"{previous_hash}|{block_data}|{nonce}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def mine_block(
    block_data: str,
    previous_hash: str,
    difficulty: int = 3,
    max_attempts: int = 5_000_000,
) -> MiningResult:
    """Find a nonce whose SHA-256 digest starts with `difficulty` leading zeros."""
    if difficulty < 1:
        raise ValueError("Difficulty must be at least 1.")

    target_prefix = "0" * difficulty
    start = time.perf_counter()

    for nonce in range(max_attempts):
        digest = compute_candidate_hash(block_data, previous_hash, nonce)
        if digest.startswith(target_prefix):
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            return MiningResult(
                block_data=block_data,
                previous_hash=previous_hash,
                difficulty=difficulty,
                nonce=nonce,
                block_hash=digest,
                attempts=nonce + 1,
                elapsed_ms=elapsed_ms,
            )

    raise RuntimeError(f"Failed to mine block within {max_attempts} attempts.")


def verify_pow(result: MiningResult) -> bool:
    """Verify a PoW result in a single SHA-256 computation."""
    recomputed = compute_candidate_hash(result.block_data, result.previous_hash, result.nonce)
    return recomputed == result.block_hash and recomputed.startswith("0" * result.difficulty)


def run_demo() -> None:
    """Benchmark mining across increasing difficulty levels."""
    print("=== Module 03: Proof-of-Work (PoW) Mining Simulator ===")
    prev_hash = "0" * 64
    block_data = "tx1: Alice -> Bob (1.5) | tx2: Bob -> Charlie (0.4)"

    for difficulty in (1, 2, 3, 4):
        result = mine_block(block_data, prev_hash, difficulty=difficulty)
        valid = verify_pow(result)
        print(
            f"  Difficulty {difficulty} | nonce={result.nonce:>7} | "
            f"attempts={result.attempts:>7} | {result.elapsed_ms:>7.2f} ms | "
            f"hash={result.block_hash[:14]}... | valid={valid}"
        )
        prev_hash = result.block_hash


if __name__ == "__main__":
    run_demo()
