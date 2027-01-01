# Module 03: Consensus Mechanisms and Blockchain Networks

> **Track:** Module 3 — Consensus, Forks & Finality  
> **Code Companions:** [`pow_simulator.py`](./pow_simulator.py) · [`pos_simulator.py`](./pos_simulator.py) · [`pbft_simulator.py`](./pbft_simulator.py)

---

## 1. Why Consensus Is Needed

In a distributed network with no central boss, nodes must agree on:
1. **Which transactions are valid** (no double spending, valid signatures).
2. **What order they happened in** (the canonical ledger history).
3. **Resisting malicious participants** who may lie, drop messages, or send conflicting blocks.

### The Byzantine Generals Problem
Imagine independent generals surrounding a city who must agree to **attack** or **retreat** using messengers — when some generals may be traitors sending conflicting messages.

- A **Byzantine Fault Tolerant (BFT)** protocol keeps honest nodes in agreement even if a fraction of nodes act arbitrarily or maliciously.
- Classic BFT systems require **`n >= 3f + 1`** total nodes to tolerate **`f`** faulty/traitorous nodes.

---

## 2. Major Consensus Mechanisms

| Mechanism | How Leader Is Chosen | Energy Cost | Finality | Typical TPS | Fault Tolerance | Examples |
|---|---|---|---|---|---|---|
| **Proof of Work (PoW)** | Solving SHA-256 hash puzzle | Very High | Probabilistic | Low (7–15) | < 50% hashpower | Bitcoin, Litecoin |
| **Proof of Stake (PoS)** | Random weighted by locked stake + slashing | Very Low | Probabilistic / Economic | Medium–High | < 33%–50% stake | Ethereum, Cardano |
| **Delegated PoS (DPoS)** | Token holders vote for a small set of delegates | Very Low | Fast | High | < 1/3 delegates | EOS, Tron |
| **PBFT** | Multi-round voting (`PRE-PREPARE → PREPARE → COMMIT`) | Very Low | Immediate | High (small `n`) | `f < n / 3` | Hyperledger, Tendermint |
| **Proof of Authority (PoA)** | Pre-approved, identity-verified validators | Very Low | Fast | High | Trusted validators | Private/consortium chains |

### Mining vs. Validating
- **Miners (PoW)** burn electricity to find a valid nonce and earn block rewards + transaction fees.
- **Validators (PoS)** lock collateral (**stake**) to propose and attest blocks; dishonest behavior triggers **slashing** (destroying part of their stake).

---

## 3. Forks & Finality

- **Temporary Fork:** Two honest miners/validators produce competing blocks at roughly the same time. Networks resolve this using a fork-choice rule (e.g., **longest / heaviest chain** in PoW).
- **Soft Fork:** Backwards-compatible protocol rule tightening (old nodes still accept new blocks).
- **Hard Fork:** Non-backwards-compatible change that permanently splits the chain if nodes disagree (e.g., Ethereum / Ethereum Classic).
- **Probabilistic Finality (PoW):** Confidence grows exponentially with confirmations (e.g., 6 blocks on Bitcoin).
- **Deterministic Finality (PBFT / BFT-PoS):** Once quorum (`>= 2f + 1`) commits a block, it is final immediately and cannot be reverted under the fault threshold.

---

## 4. Scalability Trade-offs (The Blockchain Trilemma)

Blockchains balance three competing goals:
1. **Decentralization** — Many independent nodes can participate and verify.
2. **Security** — Resistance to attacks and censorship.
3. **Scalability** — High throughput (TPS) and low confirmation latency.

Message-heavy protocols like **PBFT** achieve instant finality and high throughput but degrade as node count grows (`O(n^2)` communication). Open **PoW** chains maximize decentralization and permissionless security at the cost of lower throughput and higher latency.
