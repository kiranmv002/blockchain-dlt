"""Unit tests for Module 03: PoW, PoS, and PBFT Consensus Simulators."""

from __future__ import annotations

import pytest

from conftest import load_module

pow_sim = load_module("modules/03-consensus/pow_simulator.py", "pow_simulator")
pos_sim = load_module("modules/03-consensus/pos_simulator.py", "pos_simulator")
pbft_sim = load_module("modules/03-consensus/pbft_simulator.py", "pbft_simulator")


def test_pow_mine_and_verify() -> None:
    result = pow_sim.mine_block("tx-batch-1", "0" * 64, difficulty=2)
    assert result.block_hash.startswith("00")
    assert result.attempts == result.nonce + 1
    assert pow_sim.verify_pow(result)


def test_pow_invalid_difficulty_raises() -> None:
    with pytest.raises(ValueError, match="at least 1"):
        pow_sim.mine_block("tx-batch", "0" * 64, difficulty=0)


def test_pow_tampered_result_fails_verification() -> None:
    result = pow_sim.mine_block("legit-tx", "0" * 64, difficulty=2)
    tampered = pow_sim.MiningResult(
        block_data="tampered-tx",
        previous_hash=result.previous_hash,
        difficulty=result.difficulty,
        nonce=result.nonce,
        block_hash=result.block_hash,
        attempts=result.attempts,
        elapsed_ms=result.elapsed_ms,
    )
    assert not pow_sim.verify_pow(tampered)


def test_pos_selection_matches_stake_weighting() -> None:
    validators = [
        pos_sim.Validator("Heavy", stake=80.0),
        pos_sim.Validator("Light", stake=20.0),
    ]
    net = pos_sim.ProofOfStakeNetwork(validators, seed=123)
    counts = net.simulate_rounds(rounds=2000)

    assert counts["Heavy"] > counts["Light"]
    heavy_ratio = counts["Heavy"] / 2000
    assert 0.72 <= heavy_ratio <= 0.88


def test_pos_slashing_reduces_stake_and_tracks_count() -> None:
    validators = [pos_sim.Validator("Alice", stake=100.0)]
    net = pos_sim.ProofOfStakeNetwork(validators, seed=1)

    penalty = net.slash("Alice", penalty_fraction=0.25)
    assert penalty == 25.0
    assert validators[0].stake == 75.0
    assert validators[0].slashed_count == 1


def test_pbft_finalizes_within_fault_tolerance() -> None:
    res = pbft_sim.run_pbft_round("Block#1", total_nodes=4, faulty_nodes=1)
    assert res.finalized is True
    assert res.decided_value == "Block#1"
    assert res.commit_votes == 3


def test_pbft_halts_when_faulty_exceeds_threshold() -> None:
    res = pbft_sim.run_pbft_round("Block#1", total_nodes=4, faulty_nodes=2)
    assert res.finalized is False
    assert res.decided_value is None


def test_pbft_requires_minimum_four_nodes() -> None:
    with pytest.raises(ValueError, match="at least 4 nodes"):
        pbft_sim.run_pbft_round("Block#1", total_nodes=3, faulty_nodes=0)
