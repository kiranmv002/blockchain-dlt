"""Module 02: ECDSA Digital Signatures & Asymmetric Encryption Demo.

Demonstrates:
    - ECDSA key pair generation on secp256k1 (same curve used by Bitcoin & Ethereum)
    - Signing transactions and verifying authenticity / tamper detection
    - RSA-OAEP asymmetric encryption and decryption (public-key confidentiality)

Run standalone:
    python modules/02-cryptography/digital_signatures.py
"""

from __future__ import annotations

from dataclasses import dataclass

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, padding, rsa


@dataclass(frozen=True)
class ECDSAKeyPair:
    """Wrapper holding an ECDSA private/public key pair on secp256k1."""

    private_key: ec.EllipticCurvePrivateKey
    public_key: ec.EllipticCurvePublicKey


def generate_ecdsa_keypair() -> ECDSAKeyPair:
    """Generate a new ECDSA secp256k1 key pair."""
    private_key = ec.generate_private_key(ec.SECP256K1())
    return ECDSAKeyPair(private_key=private_key, public_key=private_key.public_key())


def sign_message(private_key: ec.EllipticCurvePrivateKey, message: str | bytes) -> bytes:
    """Sign a message using ECDSA with SHA-256."""
    payload = message.encode("utf-8") if isinstance(message, str) else message
    return private_key.sign(payload, ec.ECDSA(hashes.SHA256()))


def verify_signature(
    public_key: ec.EllipticCurvePublicKey,
    message: str | bytes,
    signature: bytes,
) -> bool:
    """Verify an ECDSA SHA-256 signature. Returns False if invalid or tampered."""
    payload = message.encode("utf-8") if isinstance(message, str) else message
    try:
        public_key.verify(signature, payload, ec.ECDSA(hashes.SHA256()))
        return True
    except InvalidSignature:
        return False


def generate_rsa_keypair(key_size: int = 2048) -> tuple[rsa.RSAPrivateKey, rsa.RSAPublicKey]:
    """Generate an RSA key pair for asymmetric encryption demos."""
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=key_size)
    return private_key, private_key.public_key()


def rsa_encrypt(public_key: rsa.RSAPublicKey, plaintext: str) -> bytes:
    """Encrypt a UTF-8 string using RSA-OAEP with SHA-256."""
    return public_key.encrypt(
        plaintext.encode("utf-8"),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )


def rsa_decrypt(private_key: rsa.RSAPrivateKey, ciphertext: bytes) -> str:
    """Decrypt RSA-OAEP ciphertext back to a UTF-8 string."""
    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )
    return plaintext.decode("utf-8")


def run_demo() -> None:
    """Demonstrate ECDSA signing/verification and RSA-OAEP encryption."""
    print("=== Module 02: Digital Signatures & Asymmetric Encryption Demo ===")

    # 1. ECDSA Digital Signatures (secp256k1)
    alice = generate_ecdsa_keypair()
    bob = generate_ecdsa_keypair()
    tx = "Alice sends 2.5 units to Bob"
    signature = sign_message(alice.private_key, tx)

    print("\n[ECDSA Digital Signatures — secp256k1]")
    print(f"  Transaction                : {tx}")
    print(f"  Signature (hex prefix)     : {signature.hex()[:24]}... ({len(signature)} bytes)")
    print(f"  Verify with Alice's pubkey : {verify_signature(alice.public_key, tx, signature)}")
    print(
        f"  Verify tampered tx         : "
        f"{verify_signature(alice.public_key, 'Alice sends 250 units to Bob', signature)}"
    )
    print(f"  Verify with Bob's pubkey   : {verify_signature(bob.public_key, tx, signature)}")

    # 2. RSA-OAEP Asymmetric Encryption
    rsa_priv, rsa_pub = generate_rsa_keypair()
    secret = "Confidential invoice #1042"
    ciphertext = rsa_encrypt(rsa_pub, secret)
    recovered = rsa_decrypt(rsa_priv, ciphertext)

    print("\n[RSA-OAEP Asymmetric Encryption]")
    print(f"  Original  : {secret}")
    print(f"  Encrypted : {ciphertext.hex()[:24]}... ({len(ciphertext)} bytes)")
    print(f"  Decrypted : {recovered}")


if __name__ == "__main__":
    run_demo()
