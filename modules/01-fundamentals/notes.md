# Module 01: Fundamentals of Blockchain and Distributed Ledger Technology

> **Course Mapping:** CSE3026 — Module 1  
> **Code Companion:** [`basic_ledger.py`](./basic_ledger.py)

---

## 1. Distributed Systems: Centralized vs. Decentralized vs. Distributed

| Model | Control | Single Point of Failure | Examples |
|---|---|---|---|
| **Centralized** | Single authority / server | Yes | Traditional bank database, client–server apps |
| **Decentralized** | Multiple independent coordinators | Reduced | Federated email, regional power grids |
| **Distributed (P2P)** | Shared across peer nodes | Minimal / None | BitTorrent, Bitcoin, Ethereum |

A **blockchain** is both *decentralized* (no single owner controls the rules) and *distributed* (every full node maintains a replicated copy of the ledger).

---

## 2. Why Blockchain Was Needed

Traditional ledgers require trusting a central intermediary (bank, registry, platform) to:
- Prevent double spending or unauthorized edits
- Keep records accurate and available
- Resolve disputes between mutually untrusting parties

Blockchain solves the **trust problem** by replacing a single trusted intermediary with **cryptography + replication + consensus**.

---

## 3. Evolution & History (Brief Timeline)

- **1991:** Haber & Stornetta propose cryptographically time-stamped digital documents.
- **1998–2005:** Early digital cash attempts (b-money, Bit Gold, Hashcash PoW).
- **2008:** Satoshi Nakamoto publishes the Bitcoin whitepaper (*Peer-to-Peer Electronic Cash System*).
- **2009:** Bitcoin Genesis Block is mined.
- **2015:** Ethereum launches programmable **smart contracts**.
- **2016–Present:** Enterprise DLTs (Hyperledger Fabric, Corda), Layer 2 scaling, DeFi, ZKPs, and RWAs.

---

## 4. What Is Distributed Ledger Technology (DLT)?

**DLT** is the broader umbrella of databases replicated, shared, and synchronized across multiple nodes without a central administrator.

- **All blockchains are DLTs**, because they distribute a shared ledger across peers.
- **Not all DLTs are blockchains** — some use alternative data structures like **DAGs (Directed Acyclic Graphs)** instead of linear chains of blocks (e.g., IOTA, Hedera).

### Key Characteristics
1. **Immutability:** Once appended and confirmed, historical records are tamper-evident.
2. **Transparency:** Participants can independently verify the ledger state.
3. **Decentralization:** No single entity unilaterally dictates history.
4. **Traceability / Auditability:** Every state change links back through cryptographic history.
5. **Security:** Protected by hashing, digital signatures, and consensus rules.

---

## 5. Core Architecture & Hash Pointers

Each block stores:
- **Index:** Block height (starting at `0`, the **Genesis Block**).
- **Timestamp:** When the block was created.
- **Transactions / Payload:** The state changes recorded in the block.
- **Previous Hash (Hash Pointer):** The SHA-256 digest of the previous block.
- **Hash:** The SHA-256 digest of the current block's fields.

```text
[ Block 0 (Genesis) ]        [ Block 1 ]                [ Block 2 ]
prev: 0000...0000    ◄────── prev: hash(Block 0) ◄───── prev: hash(Block 1)
hash: hash(Block 0)          hash: hash(Block 1)        hash: hash(Block 2)
```

Because **every block commits to its predecessor's hash**, modifying a transaction in Block 1 invalidates Block 1's hash *and* breaks the `previous_hash` pointer inside Block 2. That cascade makes tampering immediately detectable (demonstrated in `basic_ledger.py`).

### Key Components
- **Nodes:** Computers participating in the network (full nodes store & verify the ledger; light nodes verify headers/proofs).
- **Transactions:** Signed messages requesting a state change (e.g., transferring value or recording a document hash).
- **Ledger:** The ordered, append-only history of confirmed blocks.

---

## 6. Types of Blockchains

| Type | Access | Consensus Speed | Best For | Examples |
|---|---|---|---|---|
| **Public (Permissionless)** | Anyone can read, write & validate | Slower | Open money, DeFi, censorship resistance | Bitcoin, Ethereum |
| **Private (Permissioned)** | Single organization controls access | Fast | Internal audits, enterprise tracking | Private Hyperledger setups |
| **Consortium (Federated)** | Group of organizations govern jointly | Fast–Medium | Banking, supply chain, trade finance | Hyperledger Fabric, R3 Corda |
