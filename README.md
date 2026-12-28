# Blockchain & Distributed Ledger Technology (`blockchain-dlt`)

A structured, hands-on repository covering **Blockchain & Distributed Ledger Technology (DLT)** — from core fundamentals and cryptography to smart contracts, consensus, security demos, and real-world industry guides.

> Built incrementally with clean, focused commits. Each module pairs **concise study notes** with **runnable code** and **automated tests**, designed to be accessible and useful for learners and developers alike.

---

## Roadmap & Progress

| Section | Focus | Status |
|---|---|---|
| `modules/01-fundamentals/` | Blocks, hash pointers, chain validation, tamper detection & DLT concepts | ✅ Complete |
| `modules/02-cryptography/` | SHA-256, Merkle trees + SPV proofs, ECDSA digital signatures & asymmetric crypto | ⏳ Planned |
| `modules/03-consensus/` | Byzantine Generals, PoW, PoS, DPoS, PBFT, PoA, forks & finality | ⏳ Planned |
| `modules/04-platforms-contracts/` | Bitcoin vs. Ethereum, UTXO vs. Account model, EVM, gas & Hyperledger Fabric | ⏳ Planned |
| `modules/05-security-privacy/` | Double spending, 51% attack, Sybil, selfish mining, ZKP, audit checklist & law | ⏳ Planned |
| `modules/06-applications-trends/` | Supply chain, e-voting, healthcare, DeFi, Layer 2, AI + IoT | ⏳ Planned |
| `modules/07-enterprise/` | Permissioned architectures, case studies & career roadmap | ⏳ Planned |
| `contracts/` | Remix IDE guide (`README.md`) + `SimpleLedger`, `CertificateRegistry`, `SimpleToken`, `SimpleNFT`, `SupplyChainTracker`, `SimpleVoting`, `SecurityLab` | ⏳ Planned |
| `advanced-labs/` | `wallet_demo`, `mempool_simulator`, `p2p_fork_resolution`, `zkp_demo`, `defi_amm_simulator` & `api_server` | ⏳ Planned |
| `docs/` | `comparison_cheatsheets`, `transaction_lifecycle`, `layer2_scaling`, `wallets_ipfs_oracles`, `security_post_mortems`, `cbdc_tokenization_regulation` & `glossary_and_viva_qa` | ⏳ Planned |
| `examples/` | `sample_chain.json` generated ledger snapshot | ✅ Complete |
| Root tooling | `run_all_demos.py` + GitHub Actions CI (`.github/workflows/ci.yml`) | ⏳ Planned |

### Extra Additions Beyond the Base Structure
- **Contracts:** `contracts/README.md` (Remix IDE guide), `SupplyChainTracker.sol`, `SimpleVoting.sol`
- **Modules:** `modules/05-security-privacy/audit_checklist.md`, `modules/03-consensus/pbft_simulator.py`
- **Advanced Labs:** `wallet_demo.py`, `mempool_simulator.py`
- **Docs:** `comparison_cheatsheets.md`, `transaction_lifecycle.md`, `security_post_mortems.md`, `cbdc_tokenization_regulation.md`
- **Tooling & Examples:** `run_all_demos.py`, `examples/sample_chain.json`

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
blockchain-dlt/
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
