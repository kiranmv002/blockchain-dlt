"""Module 02: SHA-256 Hashing, Merkle Trees, and SPV Inclusion Proofs.

Demonstrates:
    - Deterministic SHA-256 hashing and the avalanche effect
    - Merkle tree construction (including odd-leaf duplication, as in Bitcoin)
    - Merkle root calculation for transaction batch integrity
    - Simplified Payment Verification (SPV) inclusion proof generation & verification

Run standalone:
    python modules/02-cryptography/hashing_and_merkle.py
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass


def sha256_hex(data: str | bytes) -> str:
    """Return the lowercase SHA-256 hex digest for a string or bytes payload."""
    raw = data.encode("utf-8") if isinstance(data, str) else data
    return hashlib.sha256(raw).hexdigest()


def hash_pair(left_hex: str, right_hex: str) -> str:
    """Hash two sibling hex digests concatenated in order."""
    return sha256_hex(left_hex + right_hex)


def bit_difference_ratio(hash_a: str, hash_b: str) -> float:
    """Compute the fraction of differing bits between two equal-length hex digests."""
    if len(hash_a) != len(hash_b):
        raise ValueError("Hashes must have the same length.")
    val_a = int(hash_a, 16)
    val_b = int(hash_b, 16)
    total_bits = len(hash_a) * 4
    diff_bits = (val_a ^ val_b).bit_count()
    return diff_bits / total_bits


@dataclass(frozen=True)
class ProofStep:
    """One sibling step in a Merkle inclusion proof."""

    sibling_hash: str
    position: str  # "left" or "right" relative to the running hash


class MerkleTree:
    """Binary Merkle tree over string leaves using SHA-256."""

    def __init__(self, items: list[str]) -> None:
        if not items:
            raise ValueError("Cannot build a Merkle tree from an empty list.")
        self.items: list[str] = list(items)
        self.levels: list[list[str]] = self._build_tree(self.items)

    @staticmethod
    def _build_tree(items: list[str]) -> list[list[str]]:
        current_level = [sha256_hex(item) for item in items]
        levels = [current_level]

        while len(current_level) > 1:
            if len(current_level) % 2 == 1:
                current_level = current_level + [current_level[-1]]

            next_level = [
                hash_pair(current_level[i], current_level[i + 1])
                for i in range(0, len(current_level), 2)
            ]
            levels.append(next_level)
            current_level = next_level

        return levels

    @property
    def root(self) -> str:
        """Return the Merkle root hex digest."""
        return self.levels[-1][0]

    def get_proof(self, index: int) -> list[ProofStep]:
        """Generate an SPV Merkle inclusion proof for the leaf at `index`."""
        if not 0 <= index < len(self.items):
            raise IndexError(f"Leaf index {index} out of range (0..{len(self.items) - 1}).")

        proof: list[ProofStep] = []
        idx = index

        for level in self.levels[:-1]:
            working = level + [level[-1]] if len(level) % 2 == 1 else level
            if idx % 2 == 0:
                proof.append(ProofStep(sibling_hash=working[idx + 1], position="right"))
            else:
                proof.append(ProofStep(sibling_hash=working[idx - 1], position="left"))
            idx //= 2

        return proof

    @staticmethod
    def verify_proof(item: str, proof: list[ProofStep], expected_root: str) -> bool:
        """Verify that `item` belongs to the Merkle tree with root `expected_root`."""
        current = sha256_hex(item)
        for step in proof:
            if step.position == "left":
                current = hash_pair(step.sibling_hash, current)
            elif step.position == "right":
                current = hash_pair(current, step.sibling_hash)
            else:
                raise ValueError(f"Invalid proof step position: {step.position}")
        return current == expected_root


def run_demo() -> None:
    """Demonstrate SHA-256 avalanche effect, Merkle root, and SPV proof checks."""
    print("=== Module 02: SHA-256 Hashing & Merkle Tree Demo ===")

    # 1. Avalanche effect
    msg_a = "Alice pays Bob 10.00"
    msg_b = "Alice pays Bob 10.01"
    hash_a = sha256_hex(msg_a)
    hash_b = sha256_hex(msg_b)
    ratio = bit_difference_ratio(hash_a, hash_b)
    print(f"\n[Avalanche Effect]")
    print(f"  '{msg_a}' -> {hash_a[:20]}...")
    print(f"  '{msg_b}' -> {hash_b[:20]}...")
    print(f"  Bits flipped: {ratio * 100:.2f}% (ideal ~50%)")

    # 2. Merkle tree with 5 (odd) transactions
    txs = [
        "tx1: Alice -> Bob (5)",
        "tx2: Bob -> Charlie (2)",
        "tx3: Charlie -> Diana (1)",
        "tx4: Diana -> Eve (0.5)",
        "tx5: Eve -> Alice (0.25)",
    ]
    tree = MerkleTree(txs)
    print(f"\n[Merkle Tree]")
    print(f"  Transactions : {len(txs)}")
    print(f"  Tree levels  : {len(tree.levels)}")
    print(f"  Merkle root  : {tree.root}")

    # 3. SPV inclusion proof
    target_idx = 2
    proof = tree.get_proof(target_idx)
    valid = MerkleTree.verify_proof(txs[target_idx], proof, tree.root)
    tampered = MerkleTree.verify_proof("tx3: Charlie -> Diana (999)", proof, tree.root)
    print(f"\n[SPV Inclusion Proof for index {target_idx}]")
    print(f"  Proof steps      : {len(proof)} (O(log n))")
    print(f"  Original tx valid: {valid}")
    print(f"  Tampered tx valid: {tampered}")


if __name__ == "__main__":
    run_demo()
