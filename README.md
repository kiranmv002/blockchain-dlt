# Blockchain & Distributed Ledger Technology (`blockchain-dlt-engineering`)

A structured, hands-on repository covering **Blockchain & Distributed Ledger Technology (DLT)** — aligned with the **CSE3026** syllabus while expanding into real-world engineering labs, smart contracts, security demos, and reference guides.

> Built incrementally with clean, focused commits. Each module pairs **concise study notes** with **runnable code** and **automated tests**.

---

## Roadmap & Progress

| Section | Focus | Status |
|---|---|---|
| `modules/01-fundamentals/` | Blocks, hash pointers, chain validation, tamper detection & DLT concepts | ✅ Complete |
| `modules/02-cryptography/` | SHA-256, Merkle trees + SPV proofs, ECDSA digital signatures | ⏳ Planned |
| `modules/03-consensus/` | Byzantine Generals, PoW, PoS, DPoS, PBFT, PoA, forks & finality | ⏳ Planned |
| `modules/04-platforms-contracts/` | Bitcoin vs. Ethereum, UTXO vs. Account model, EVM, gas & Hyperledger Fabric | ⏳ Planned |
| `modules/05-security-privacy/` | Double spending, 51% attack, Sybil, selfish mining, ZKP & auditing | ⏳ Planned |
| `modules/06-applications-trends/` | Supply chain, e-voting, healthcare, DeFi, Layer 2, AI + IoT | ⏳ Planned |
| `modules/07-enterprise/` | Permissioned architectures, case studies & career roadmap | ⏳ Planned |
| `contracts/` | Remix-ready Solidity contracts (`SimpleLedger`, `CertificateRegistry`, `SupplyChainTracker`, `SimpleVoting`, `SecurityLab`, tokens) | ⏳ Planned |
| `advanced-labs/` | Wallet derivation, mempool priority queue, P2P fork resolution, ZKP, DeFi AMM & Flask API | ⏳ Planned |
| `docs/` | Cheat sheets, transaction lifecycle diagram, Layer 2, post-mortems & viva Q&A | ⏳ Planned |

---

## Quick Start (Day 1 — Module 01)

```bash
# 1. Run the basic ledger & tamper-detection demo
python modules/01-fundamentals/basic_ledger.py

# 2. Run automated tests
pytest
```

---

## Repository Layout (Current)

```text
blockchain-dlt-engineering/
├── modules/
│   └── 01-fundamentals/
│       ├── basic_ledger.py     # Core Block & Ledger implementation with tamper detection
│       └── notes.md            # DLT fundamentals, architecture & blockchain types
├── examples/
│   └── sample_chain.json       # Generated sample ledger output
├── tests/
│   ├── conftest.py             # Shared loader for hyphenated module folders
│   └── test_ledger.py          # Unit tests for Module 01
├── .gitignore
├── LICENSE                     # MIT License
├── requirements.txt
└── README.md
```

---

## License

This project is licensed under the [MIT License](LICENSE).
