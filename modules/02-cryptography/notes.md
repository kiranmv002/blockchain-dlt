# Module 02: Cryptographic Foundations

> **Track:** Module 2 — Cryptography & Integrity  
> **Code Companions:** [`hashing_and_merkle.py`](./hashing_and_merkle.py) · [`digital_signatures.py`](./digital_signatures.py)

---

## 1. Cryptographic Hash Functions

A **cryptographic hash function** maps an input of any size to a fixed-size digest (for **SHA-256**, always **256 bits / 64 hex characters**).

### Core Security Properties
1. **Deterministic:** Same input always produces the exact same output.
2. **Fast to Compute:** Hashing large payloads takes microseconds.
3. **Pre-image Resistance (One-Way):** Practically impossible to recover the original input from its hash.
4. **Second Pre-image Resistance:** Given `x`, hard to find a different `y` where `H(x) == H(y)`.
5. **Collision Resistance:** Hard to find *any* two distinct inputs `x != y` with `H(x) == H(y)`.
6. **Avalanche Effect:** Flipping even 1 character/bit changes **~50%** of the output bits unpredictably.

### Why Blockchains Use SHA-256
- Linking blocks via hash pointers (`previous_hash`)
- Summarizing transactions with **Merkle roots**
- Proof-of-Work mining puzzles
- Deriving addresses and integrity checksums

---

## 2. Merkle Trees & SPV Inclusion Proofs

A **Merkle tree** hashes transactions in pairs bottom-up until a single **Merkle root** represents the entire block:

```text
               [ Merkle Root ]
               /             \
         [ H(AB) ]         [ H(CD) ]
          /     \           /     \
     [ H(A) ] [ H(B) ] [ H(C) ] [ H(D) ]
        |        |        |        |
       txA      txB      txC      txD
```

- **Odd leaf rule (Bitcoin-style):** If a level has an odd number of nodes, the last hash is duplicated before pairing.
- **Tamper evidence:** Changing a single transaction changes its leaf hash and cascades all the way to the root.
- **SPV (Simplified Payment Verification):** A light client can verify `txC` is included in a block using only **`O(log n)` sibling hashes** (the Merkle proof) instead of downloading all transactions.

---

## 3. Public-Key (Asymmetric) Cryptography

Unlike symmetric encryption (one shared secret key), asymmetric cryptography uses a **mathematically linked key pair**:
- **Private Key:** Kept strictly secret. Used to **sign** transactions or **decrypt** messages.
- **Public Key:** Shared openly. Used to **verify** signatures or **encrypt** messages.

### Encryption vs. Digital Signatures

| Goal | Sender Uses | Receiver Uses | Security Guarantee |
|---|---|---|---|
| **Confidentiality (Encryption)** | Receiver's **public** key | Receiver's **private** key | Only the receiver can read it |
| **Authentication (Digital Signature)** | Sender's **private** key | Sender's **public** key | Proves who signed it + detects edits |

---

## 4. ECDSA Digital Signatures (`secp256k1`)

Blockchains such as **Bitcoin** and **Ethereum** use **ECDSA** (Elliptic Curve Digital Signature Algorithm) on the **`secp256k1`** curve because it provides strong security with much smaller keys than RSA:
- **Authentication:** Only the holder of the private key can produce a valid signature for a transaction.
- **Integrity:** Modifying even one byte of the signed message causes verification to fail.
- **Non-repudiation:** The signer cannot credibly deny authorizing the signed message.

---

## 5. Identity, Authentication & PKI

- In **public blockchains**, there is no central login server — your **key pair is your identity**, and your wallet address is derived from your public key.
- In **permissioned/enterprise DLTs** (e.g., Hyperledger Fabric), a **PKI (Public Key Infrastructure)** and Certificate Authority (CA) issue X.509 certificates binding real-world identities to public keys.
- **Golden Rule:** *Whoever controls the private key controls the account.* Key loss is irreversible in self-custody systems.
