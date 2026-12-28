"""Unit tests for Module 01: Basic Blockchain Ledger."""

from __future__ import annotations

import json
import pytest

from conftest import load_module

basic_ledger = load_module("modules/01-fundamentals/basic_ledger.py", "basic_ledger")
BlockchainLedger = basic_ledger.BlockchainLedger
GENESIS_PREVIOUS_HASH = basic_ledger.GENESIS_PREVIOUS_HASH
build_demo_ledger = basic_ledger.build_demo_ledger


def test_genesis_block_initialized() -> None:
    ledger = BlockchainLedger(genesis_timestamp="2026-12-28T00:00:00+00:00")
    assert len(ledger.chain) == 1
    genesis = ledger.chain[0]
    assert genesis.index == 0
    assert genesis.previous_hash == GENESIS_PREVIOUS_HASH
    assert len(genesis.hash) == 64
    assert ledger.is_valid()


def test_add_block_links_hash_pointer() -> None:
    ledger = BlockchainLedger(genesis_timestamp="2026-12-28T00:00:00+00:00")
    b1 = ledger.add_block([{"from": "Alice", "to": "Bob", "amount": 15}])
    b2 = ledger.add_block([{"from": "Bob", "to": "Charlie", "amount": 5}])

    assert b1.index == 1
    assert b1.previous_hash == ledger.chain[0].hash
    assert b2.index == 2
    assert b2.previous_hash == b1.hash
    assert ledger.is_valid()


def test_empty_transactions_rejected() -> None:
    ledger = BlockchainLedger()
    with pytest.raises(ValueError, match="at least one transaction"):
        ledger.add_block([])


def test_tamper_detection_on_modified_payload() -> None:
    ledger = build_demo_ledger()
    assert ledger.is_valid()

    ledger.chain[1].transactions[0]["amount"] = 9999.0
    valid, message = ledger.validate()
    assert not valid
    assert "Block 1 tampered" in message


def test_tamper_detection_even_after_recomputing_hash() -> None:
    ledger = build_demo_ledger()
    ledger.chain[1].transactions[0]["amount"] = 9999.0
    ledger.chain[1].hash = ledger.chain[1].calculate_hash()

    valid, message = ledger.validate()
    assert not valid
    assert "previous_hash mismatch" in message


def test_json_serialization_matches_chain() -> None:
    ledger = build_demo_ledger()
    parsed = json.loads(ledger.to_json())
    assert len(parsed) == 3
    assert parsed[0]["previous_hash"] == GENESIS_PREVIOUS_HASH
    assert parsed[1]["previous_hash"] == parsed[0]["hash"]
    assert parsed[2]["previous_hash"] == parsed[1]["hash"]
