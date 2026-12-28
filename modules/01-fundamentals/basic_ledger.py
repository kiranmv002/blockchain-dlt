"""Module 01: Basic Blockchain Ledger with SHA-256 Hash Pointers.

Demonstrates the core building blocks of a Distributed Ledger Technology (DLT)
system:
    - Genesis block creation
    - Deterministic SHA-256 block hashing
    - Hash-pointer linking (each block references the previous block's hash)
    - Chain integrity validation and tamper detection

Run standalone:
    python modules/01-fundamentals/basic_ledger.py

Export a sample JSON snapshot:
    python modules/01-fundamentals/basic_ledger.py --export examples/sample_chain.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


GENESIS_PREVIOUS_HASH = "0" * 64


@dataclass
class Block:
    """Represents a single block linked to its predecessor via previous_hash."""

    index: int
    timestamp: str
    transactions: list[dict[str, Any]]
    previous_hash: str
    hash: str = field(init=False)

    def __post_init__(self) -> None:
        self.hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        """Compute a deterministic SHA-256 digest of the block contents."""
        payload = {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
        }
        encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    def to_dict(self) -> dict[str, Any]:
        """Serialize the block to a JSON-compatible dictionary."""
        return asdict(self)


class BlockchainLedger:
    """A minimal append-only hash-linked ledger."""

    def __init__(self, genesis_timestamp: str | None = None) -> None:
        self.chain: list[Block] = []
        self._create_genesis_block(timestamp=genesis_timestamp)

    def _create_genesis_block(self, timestamp: str | None = None) -> None:
        ts = timestamp or datetime.now(timezone.utc).isoformat()
        genesis = Block(
            index=0,
            timestamp=ts,
            transactions=[{"message": "Genesis Block — Ledger Initialized"}],
            previous_hash=GENESIS_PREVIOUS_HASH,
        )
        self.chain.append(genesis)

    @property
    def latest_block(self) -> Block:
        """Return the most recent block in the chain."""
        return self.chain[-1]

    def add_block(
        self,
        transactions: list[dict[str, Any]],
        timestamp: str | None = None,
    ) -> Block:
        """Append a new block referencing the current latest block's hash."""
        if not transactions:
            raise ValueError("A block must contain at least one transaction.")

        ts = timestamp or datetime.now(timezone.utc).isoformat()
        new_block = Block(
            index=len(self.chain),
            timestamp=ts,
            transactions=transactions,
            previous_hash=self.latest_block.hash,
        )
        self.chain.append(new_block)
        return new_block

    def validate(self) -> tuple[bool, str]:
        """Verify every block's hash integrity and hash-pointer linkage."""
        if not self.chain:
            return False, "Chain is empty."

        genesis = self.chain[0]
        if genesis.previous_hash != GENESIS_PREVIOUS_HASH:
            return False, "Genesis block has an invalid previous_hash."
        if genesis.hash != genesis.calculate_hash():
            return False, "Genesis block hash does not match its contents."

        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.index != i:
                return False, f"Block {i} has mismatched index {current.index}."

            recomputed = current.calculate_hash()
            if current.hash != recomputed:
                return (
                    False,
                    f"Block {current.index} tampered: stored hash does not match recomputed hash.",
                )

            if current.previous_hash != previous.hash:
                return (
                    False,
                    f"Chain broken between Block {previous.index} and Block {current.index}: "
                    "previous_hash mismatch.",
                )

        return True, f"Valid chain with {len(self.chain)} blocks."

    def is_valid(self) -> bool:
        """Convenience boolean wrapper around validate()."""
        valid, _ = self.validate()
        return valid

    def to_list(self) -> list[dict[str, Any]]:
        """Return the entire ledger as a list of dictionaries."""
        return [block.to_dict() for block in self.chain]

    def to_json(self, indent: int = 2) -> str:
        """Serialize the entire ledger to formatted JSON."""
        return json.dumps(self.to_list(), indent=indent)


def build_demo_ledger() -> BlockchainLedger:
    """Create a deterministic sample ledger for demos and JSON snapshots."""
    ledger = BlockchainLedger(genesis_timestamp="2026-12-28T00:00:00+00:00")
    ledger.add_block(
        transactions=[
            {"sender": "Alice", "recipient": "Bob", "amount": 25.0, "note": "Lab equipment"},
            {"sender": "Bob", "recipient": "Charlie", "amount": 10.0, "note": "Book share"},
        ],
        timestamp="2026-12-28T00:05:00+00:00",
    )
    ledger.add_block(
        transactions=[
            {"sender": "Charlie", "recipient": "Diana", "amount": 7.5, "note": "Coffee split"},
        ],
        timestamp="2026-12-28T00:10:00+00:00",
    )
    return ledger


def run_demo(export_path: Path | None = None) -> None:
    """Run an interactive printout demonstrating creation and tamper detection."""
    ledger = build_demo_ledger()

    if export_path is not None:
        export_path.parent.mkdir(parents=True, exist_ok=True)
        export_path.write_text(ledger.to_json() + "\n", encoding="utf-8")
        print(f"Exported sample ledger to {export_path}")
        return

    print("=== Basic Blockchain Ledger Demo ===")
    for block in ledger.chain:
        print(
            f"Block #{block.index} | "
            f"prev={block.previous_hash[:12]}... | "
            f"hash={block.hash[:12]}... | "
            f"txs={len(block.transactions)}"
        )

    valid, message = ledger.validate()
    print(f"\n[Check 1] Valid? {valid} — {message}")

    # Simulate tampering with a historical transaction
    print("\n--- Simulating tamper on Block #1 (changing amount 25.0 -> 2500.0) ---")
    ledger.chain[1].transactions[0]["amount"] = 2500.0
    valid, message = ledger.validate()
    print(f"[Check 2] Valid? {valid} — {message}")

    # Even if an attacker recomputes Block #1's hash, Block #2's pointer breaks
    print("\n--- Attacker recomputes Block #1's hash ---")
    ledger.chain[1].hash = ledger.chain[1].calculate_hash()
    valid, message = ledger.validate()
    print(f"[Check 3] Valid? {valid} — {message}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Basic Blockchain Ledger demo (Module 01).")
    parser.add_argument(
        "--export",
        type=Path,
        default=None,
        help="Optional path to export the sample chain as JSON.",
    )
    args = parser.parse_args()
    run_demo(export_path=args.export)


if __name__ == "__main__":
    main()
