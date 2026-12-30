"""Unit tests for Module 02: SHA-256, Merkle Trees, SPV Proofs & Signatures."""

from __future__ import annotations

import pytest

from conftest import load_module

hashing_and_merkle = load_module(
    "modules/02-cryptography/hashing_and_merkle.py",
    "hashing_and_merkle",
)
digital_signatures = load_module(
    "modules/02-cryptography/digital_signatures.py",
    "digital_signatures",
)

MerkleTree = hashing_and_merkle.MerkleTree
sha256_hex = hashing_and_merkle.sha256_hex
bit_difference_ratio = hashing_and_merkle.bit_difference_ratio

generate_ecdsa_keypair = digital_signatures.generate_ecdsa_keypair
sign_message = digital_signatures.sign_message
verify_signature = digital_signatures.verify_signature
generate_rsa_keypair = digital_signatures.generate_rsa_keypair
rsa_encrypt = digital_signatures.rsa_encrypt
rsa_decrypt = digital_signatures.rsa_decrypt


def test_sha256_deterministic_and_avalanche() -> None:
    h1 = sha256_hex("hello blockchain")
    h2 = sha256_hex("hello blockchain")
    h3 = sha256_hex("hello blockchaim")

    assert h1 == h2
    assert len(h1) == 64
    ratio = bit_difference_ratio(h1, h3)
    assert 0.30 <= ratio <= 0.70


def test_merkle_tree_empty_raises() -> None:
    with pytest.raises(ValueError, match="empty list"):
        MerkleTree([])


def test_merkle_tree_single_leaf() -> None:
    tree = MerkleTree(["only-tx"])
    assert tree.root == sha256_hex("only-tx")
    assert tree.get_proof(0) == []
    assert MerkleTree.verify_proof("only-tx", [], tree.root)


@pytest.mark.parametrize("count", [2, 3, 4, 5, 7])
def test_merkle_spv_proof_valid_and_tamper_rejected(count: int) -> None:
    txs = [f"tx-{i}: sender->recipient:{i}" for i in range(count)]
    tree = MerkleTree(txs)

    for idx, tx in enumerate(txs):
        proof = tree.get_proof(idx)
        assert MerkleTree.verify_proof(tx, proof, tree.root)
        assert not MerkleTree.verify_proof(tx + "-tampered", proof, tree.root)


def test_ecdsa_sign_verify_and_tamper_detection() -> None:
    alice = generate_ecdsa_keypair()
    bob = generate_ecdsa_keypair()
    message = "Transfer 5 units from Alice to Bob"

    sig = sign_message(alice.private_key, message)
    assert verify_signature(alice.public_key, message, sig)
    assert not verify_signature(alice.public_key, message + "!", sig)
    assert not verify_signature(bob.public_key, message, sig)


def test_rsa_oaep_encrypt_decrypt_roundtrip() -> None:
    priv, pub = generate_rsa_keypair(key_size=2048)
    secret = "Invoice #2026-02 confidential payload"

    ciphertext = rsa_encrypt(pub, secret)
    assert ciphertext != secret.encode("utf-8")
    assert rsa_decrypt(priv, ciphertext) == secret
