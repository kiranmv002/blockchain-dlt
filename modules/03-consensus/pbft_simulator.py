"""Module 03: Simplified PBFT (Practical Byzantine Fault Tolerance) Simulator.

Demonstrates:
    - Quorum rule: n >= 3f + 1 nodes can tolerate up to f Byzantine (faulty) nodes
    - Three-phase PBFT flow: PRE-PREPARE -> PREPARE -> COMMIT
    - Immediate deterministic finality when >= 2f + 1 matching commits occur
    - Consensus failure when faulty nodes exceed the f threshold

Run standalone:
    python modules/03-consensus/pbft_simulator.py
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class PBFTResult:
    """Outcome of a single PBFT consensus round."""

    proposed_value: str
    total_nodes: int
    faulty_nodes: int
    max_tolerable_faults: int
    quorum_size: int
    prepare_votes: int
    commit_votes: int
    finalized: bool
    decided_value: str | None
    reason: str


def run_pbft_round(
    proposed_value: str,
    total_nodes: int = 4,
    faulty_nodes: int = 1,
) -> PBFTResult:
    """Simulate a simplified PBFT round with `faulty_nodes` Byzantine replicas.

    Honest nodes echo `proposed_value`. Faulty nodes send conflicting/invalid votes
    that cannot help achieve the honest quorum.
    """
    if total_nodes < 4:
        raise ValueError("PBFT requires at least 4 nodes (n >= 3f + 1 for f >= 1).")
    if not 0 <= faulty_nodes <= total_nodes:
        raise ValueError("faulty_nodes must be between 0 and total_nodes.")

    max_faults = (total_nodes - 1) // 3
    quorum = 2 * max_faults + 1
    honest_nodes = total_nodes - faulty_nodes

    # Phase 1: PRE-PREPARE (primary broadcasts proposed_value)
    # Phase 2: PREPARE (each replica broadcasts its prepare vote)
    prepare_messages = [proposed_value] * honest_nodes + ["INVALID_PREPARE"] * faulty_nodes
    prepare_tally = Counter(prepare_messages)
    prepare_votes = prepare_tally[proposed_value]

    if prepare_votes < quorum:
        return PBFTResult(
            proposed_value=proposed_value,
            total_nodes=total_nodes,
            faulty_nodes=faulty_nodes,
            max_tolerable_faults=max_faults,
            quorum_size=quorum,
            prepare_votes=prepare_votes,
            commit_votes=0,
            finalized=False,
            decided_value=None,
            reason=f"PREPARE quorum missed ({prepare_votes}/{quorum} votes needed).",
        )

    # Phase 3: COMMIT (nodes receiving >= quorum prepares broadcast commit)
    commit_messages = [proposed_value] * honest_nodes + ["INVALID_COMMIT"] * faulty_nodes
    commit_tally = Counter(commit_messages)
    commit_votes = commit_tally[proposed_value]

    if commit_votes >= quorum:
        return PBFTResult(
            proposed_value=proposed_value,
            total_nodes=total_nodes,
            faulty_nodes=faulty_nodes,
            max_tolerable_faults=max_faults,
            quorum_size=quorum,
            prepare_votes=prepare_votes,
            commit_votes=commit_votes,
            finalized=True,
            decided_value=proposed_value,
            reason=f"Finalized immediately with {commit_votes}/{total_nodes} matching COMMIT votes.",
        )

    return PBFTResult(
        proposed_value=proposed_value,
        total_nodes=total_nodes,
        faulty_nodes=faulty_nodes,
        max_tolerable_faults=max_faults,
        quorum_size=quorum,
        prepare_votes=prepare_votes,
        commit_votes=commit_votes,
        finalized=False,
        decided_value=None,
        reason=f"COMMIT quorum missed ({commit_votes}/{quorum} votes needed).",
    )


def run_demo() -> None:
    """Compare a safe PBFT round (f=1 with n=4) against an unsafe round (f=2 with n=4)."""
    print("=== Module 03: Simplified PBFT Consensus Simulator ===")

    for faulty in (0, 1, 2):
        res = run_pbft_round("Block#42:hash=abc123", total_nodes=4, faulty_nodes=faulty)
        status = "FINALIZED" if res.finalized else "HALTED"
        print(
            f"\n[Scenario: n={res.total_nodes}, f={res.faulty_nodes} "
            f"(max tolerable={res.max_tolerable_faults}, quorum={res.quorum_size})]"
        )
        print(f"  Status        : {status}")
        print(f"  Prepare votes : {res.prepare_votes} | Commit votes: {res.commit_votes}")
        print(f"  Reason        : {res.reason}")


if __name__ == "__main__":
    run_demo()
