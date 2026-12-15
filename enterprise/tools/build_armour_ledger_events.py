#!/usr/bin/env python3
"""
GRECO Armour Hash-Chained Ledger Event Adapter v0.1

Reads enterprise verdict packets and writes:
- JSONL ledger events
- JSON report
- Markdown report

No external dependencies.
No mutation of source packets.
"""

import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List

SOURCE = Path("tests/fixtures/enterprise_verdict_packet_examples_v0_1.json")
OUT_JSONL = Path("output/armour_ledger_events_v0_1.jsonl")
OUT_REPORT_JSON = Path("output/armour_ledger_event_adapter_report_v0_1.json")
OUT_REPORT_MD = Path("output/armour_ledger_event_adapter_report_v0_1.md")
Path("output").mkdir(exist_ok=True)

VALID_VERDICTS = {
    "ALLOW",
    "DAMP",
    "RELOOP",
    "SNAP_RESET",
    "BLOCK",
    "ESCALATE",
    "HUMAN_REVIEW",
}


def canonical(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def make_payload_hash(packet: Dict[str, Any]) -> str:
    return sha256_text(canonical(packet))


def make_event(packet: Dict[str, Any], index: int, previous_hash: str) -> Dict[str, Any]:
    final_verdict = packet.get("final_verdict")
    if final_verdict not in VALID_VERDICTS:
        raise ValueError(f"Invalid final_verdict in packet {packet.get('merger_id')}: {final_verdict}")

    payload_hash = make_payload_hash(packet)

    event_without_hash = {
        "event_index": index,
        "event_id": f"ARM_LEDGER_EVENT_{index:04d}",
        "event_type": "ENTERPRISE_VERDICT",
        "source_merger_id": packet["merger_id"],
        "final_verdict": final_verdict,
        "reason_code": packet.get("reason_code", ""),
        "previous_hash": previous_hash,
        "payload_hash": payload_hash,
        "payload": packet,
    }

    event_hash = sha256_text(previous_hash + "\n" + canonical(event_without_hash))

    return {
        **event_without_hash,
        "event_hash": event_hash,
    }


def verify_chain(events: List[Dict[str, Any]]) -> List[str]:
    errors: List[str] = []
    expected_previous = ""

    for event in events:
        idx = event["event_index"]

        if event["previous_hash"] != expected_previous:
            errors.append(
                f"event {idx}: previous_hash mismatch; expected {expected_previous}, got {event['previous_hash']}"
            )

        claimed_hash = event["event_hash"]
        event_without_hash = {k: v for k, v in event.items() if k != "event_hash"}
        recomputed = sha256_text(event["previous_hash"] + "\n" + canonical(event_without_hash))

        if claimed_hash != recomputed:
            errors.append(
                f"event {idx}: event_hash mismatch; expected {recomputed}, got {claimed_hash}"
            )

        payload_hash = make_payload_hash(event["payload"])
        if payload_hash != event["payload_hash"]:
            errors.append(
                f"event {idx}: payload_hash mismatch; expected {payload_hash}, got {event['payload_hash']}"
            )

        expected_previous = claimed_hash

    return errors


def main() -> int:
    packets = json.loads(SOURCE.read_text())

    events: List[Dict[str, Any]] = []
    previous_hash = ""

    for index, packet in enumerate(packets):
        event = make_event(packet, index, previous_hash)
        events.append(event)
        previous_hash = event["event_hash"]

    chain_errors = verify_chain(events)

    OUT_JSONL.write_text(
        "\n".join(canonical(event) for event in events) + "\n"
    )

    verdict_counts: Dict[str, int] = {}
    for event in events:
        verdict_counts[event["final_verdict"]] = verdict_counts.get(event["final_verdict"], 0) + 1

    report = {
        "adapter": "GRECO Armour Hash-Chained Ledger Event Adapter v0.1",
        "source": str(SOURCE),
        "jsonl_output": str(OUT_JSONL),
        "event_count": len(events),
        "first_hash": events[0]["event_hash"] if events else "",
        "last_hash": events[-1]["event_hash"] if events else "",
        "verdict_counts": verdict_counts,
        "chain_status": "PASS" if not chain_errors else "FAIL",
        "chain_errors": chain_errors,
    }

    OUT_REPORT_JSON.write_text(json.dumps(report, indent=2) + "\n")

    md = [
        "# GRECO Armour Ledger Event Adapter Report v0.1",
        "",
        f"Source: `{SOURCE}`",
        f"JSONL output: `{OUT_JSONL}`",
        f"Event count: {report['event_count']}",
        f"Chain status: {report['chain_status']}",
        f"First hash: `{report['first_hash']}`",
        f"Last hash: `{report['last_hash']}`",
        "",
        "## Verdict Counts",
        "",
    ]

    for verdict, count in sorted(verdict_counts.items()):
        md.append(f"- {verdict}: {count}")

    if chain_errors:
        md.extend(["", "## Chain Errors", ""])
        for err in chain_errors:
            md.append(f"- {err}")

    OUT_REPORT_MD.write_text("\n".join(md) + "\n")

    print(json.dumps(report, indent=2))
    return 0 if not chain_errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
