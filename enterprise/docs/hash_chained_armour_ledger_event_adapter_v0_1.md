# GRECO Armour Hash-Chained Ledger Event Adapter v0.1

## Purpose

Convert enterprise verdict packets into hash-chained Armour ledger events.

This layer creates replayable, tamper-evident event records from deterministic verdict packets.

## Inputs

- tests/fixtures/enterprise_verdict_packet_examples_v0_1.json

## Outputs

- output/armour_ledger_events_v0_1.jsonl
- output/armour_ledger_event_adapter_report_v0_1.json
- output/armour_ledger_event_adapter_report_v0_1.md

## Core Rule

The ledger records what happened.

The ledger does not silently mutate upstream packets.

The ledger does not prove that data cannot be deleted.

It provides tamper-evident chaining by linking each event hash to the previous event hash.

## Event Hash Rule

Each event hash is computed from:

previous_hash + canonical_json(event_without_event_hash)

## Non-Claims

This is not a blockchain.

This is not legal proof.

This is not production-grade key management.

This is a deterministic audit chain suitable for local replay and development verification.
