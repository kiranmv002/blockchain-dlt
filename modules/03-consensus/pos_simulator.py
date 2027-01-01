"""Module 03: Proof-of-Stake (PoS) Weighted Validator Simulator.

Demonstrates:
    - Stake-weighted validator selection (higher stake -> proportionally higher odds)
    - Comparing empirical selection frequencies against theoretical stake shares
    - Slashing penalty when a validator misbehaves (equivocation / double-signing)

Run standalone:
    python modules/03-consensus/pos_simulator.py
"""

from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass
class Validator:
    """Represents a PoS validator with a bonded stake."""

    name: str
    stake: float
    slashed_count: int = 0

    @property
    def is_active(self) -> bool:
        return self.stake > 0


class ProofOfStakeNetwork:
    """Simulates stake-weighted block proposer selection and slashing."""

    def __init__(self, validators: list[Validator], seed: int | None = 42) -> None:
        if not validators:
            raise ValueError("Validator list cannot be empty.")
        self.validators = list(validators)
        self._rng = random.Random(seed)

    @property
    def total_stake(self) -> float:
        return sum(v.stake for v in self.validators if v.is_active)

    def select_proposer(self) -> Validator:
        """Select the next block proposer proportional to active stake."""
        active = [v for v in self.validators if v.is_active]
        if not active:
            raise RuntimeError("No active validators with positive stake.")

        weights = [v.stake for v in active]
        return self._rng.choices(active, weights=weights, k=1)[0]

    def simulate_rounds(self, rounds: int = 1000) -> dict[str, int]:
        """Run `rounds` proposer selections and count wins per validator."""
        if rounds < 1:
            raise ValueError("Rounds must be at least 1.")

        counts = {v.name: 0 for v in self.validators}
        for _ in range(rounds):
            winner = self.select_proposer()
            counts[winner.name] += 1
        return counts

    def slash(self, validator_name: str, penalty_fraction: float = 0.5) -> float:
        """Slash a misbehaving validator's stake by `penalty_fraction`."""
        if not 0.0 < penalty_fraction <= 1.0:
            raise ValueError("penalty_fraction must be in (0, 1].")

        for validator in self.validators:
            if validator.name == validator_name:
                penalty = round(validator.stake * penalty_fraction, 4)
                validator.stake = round(validator.stake - penalty, 4)
                validator.slashed_count += 1
                return penalty
        raise KeyError(f"Validator '{validator_name}' not found.")


def run_demo() -> None:
    """Run a 10,000-round PoS simulation and demonstrate slashing."""
    print("=== Module 03: Proof-of-Stake (PoS) Validator Simulator ===")
    validators = [
        Validator("Alice", stake=50.0),
        Validator("Bob", stake=30.0),
        Validator("Charlie", stake=15.0),
        Validator("Diana", stake=5.0),
    ]
    network = ProofOfStakeNetwork(validators, seed=42)
    rounds = 10_000
    counts = network.simulate_rounds(rounds=rounds)
    total = network.total_stake

    print(f"\n[Proposer Selection over {rounds:,} rounds]")
    for v in validators:
        expected_pct = (v.stake / total) * 100.0
        actual_pct = (counts[v.name] / rounds) * 100.0
        print(
            f"  {v.name:<8} | stake={v.stake:>5.1f} ({expected_pct:>5.1f}%) | "
            f"selected={counts[v.name]:>4} ({actual_pct:>5.1f}%)"
        )

    penalty = network.slash("Alice", penalty_fraction=0.5)
    print(f"\n[Slashing Event] Alice double-signed! Penalty: {penalty:.1f} stake removed.")
    alice = next(v for v in validators if v.name == "Alice")
    print(f"  Alice remaining stake: {alice.stake:.1f} (slashed_count={alice.slashed_count})")


if __name__ == "__main__":
    run_demo()
