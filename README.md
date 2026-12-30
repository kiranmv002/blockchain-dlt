# Blockchain & Distributed Ledger Technology (`blockchain-dlt`)

A structured, hands-on repository covering **Blockchain & Distributed Ledger Technology (DLT)** — from core fundamentals and cryptography to smart contracts, consensus, security demos, and real-world industry guides.

> Built incrementally with clean, focused commits. Each module pairs **concise study notes** with **runnable code** and **automated tests**, designed to be accessible and useful for learners and developers alike.

---

## Roadmap & Progress

| Section | Focus | Status |
|---|---|---|
| `modules/01-fundamentals/` | Blocks, hash pointers, chain validation, tamper detection & DLT concepts | ✅ Complete |
| `modules/02-cryptography/` | SHA-256, Merkle trees + SPV proofs, ECDSA digital signatures & asymmetric crypto | ✅ Complete |

### Extra Additions Beyond the Base Structure
- **Contracts:** `contracts/README.md` (Remix IDE guide), `SupplyChainTracker.sol`, `SimpleVoting.sol`
- **Modules:** `modules/05-security-privacy/audit_checklist.md`, `modules/03-consensus/pbft_simulator.py`
- **Advanced Labs:** `wallet_demo.py`, `mempool_simulator.py`
- **Docs:** `comparison_cheatsheets.md`, `transaction_lifecycle.md`, `security_post_mortems.md`, `cbdc_tokenization_regulation.md`
- **Tooling & Examples:** `run_all_demos.py`, `examples/sample_chain.json`

---

## Quick Start

```bash
# Module 01 — Basic ledger & tamper detection
python modules/01-fundamentals/basic_ledger.py

# Module 02 — SHA-256, Merkle trees & SPV proofs
python modules/02-cryptography/hashing_and_merkle.py

# Module 02 — ECDSA digital signatures & RSA-OAEP encryption
python modules/02-cryptography/digital_signatures.py

# Run all automated tests
pytest
```

---

## Repository Layout (Current)

```text
blockchain-dlt/
├── modules/
│   ├── 01-fundamentals/
│   │   ├── basic_ledger.py         # Core Block & Ledger implementation with tamper detection
│   │   └── notes.md                # DLT fundamentals, architecture & blockchain types
│   └── 02-cryptography/
│       ├── hashing_and_merkle.py   # SHA-256 avalanche demo, Merkle tree & SPV proofs
│       ├── digital_signatures.py   # ECDSA (secp256k1) signatures & RSA-OAEP encryption
│       └── notes.md                # Hash properties, PKI & asymmetric crypto notes
├── examples/
│   └── sample_chain.json           # Generated sample ledger output
├── tests/
│   ├── conftest.py                 # Shared loader for hyphenated module folders
│   ├── test_ledger.py              # Unit tests for Module 01
│   └── test_crypto.py              # Unit tests for Module 02
├── .gitignore
├── LICENSE                         # MIT License
├── requirements.txt
└── README.md
```

---

## License

This project is licensed under the [MIT License](LICENSE).
