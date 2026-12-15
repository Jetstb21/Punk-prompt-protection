#!/usr/bin/env python3
"""Append a GRECO enterprise intake event to a local JSONL ledger."""

from __future__ import annotations

from __future__ import annotations

import argparse
import json
from pathlib import Path

from greco21.enterprise_intake import build_enterprise_intake_packet


DEFAULT_LEDGER = Path("output/enterprise_intake_events_v0_1.jsonl")
Path("output").mkdir(exist_ok=True)


def _last_event_hash(path: Path) -> str | None:
    if not path.exists():
        return None
    last_line = None
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                last_line = line
    if last_line is None:
        return None
    return json.loads(last_line)["ledger_event"]["event_hash"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", help="Raw text to intake and append.")
    parser.add_argument("--source", default="cli", help="Source label for packet identity.")
    parser.add_argument(
        "--ledger",
        default=str(DEFAULT_LEDGER),
        help="JSONL ledger path. Defaults to output/enterprise_intake_events_v0_1.jsonl.",
    )
    args = parser.parse_args()

    ledger_path = Path(args.ledger)
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    packet = build_enterprise_intake_packet(
        args.text,
        source=args.source,
        prior_event_hash=_last_event_hash(ledger_path),
    )
    with ledger_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(packet, sort_keys=True) + "\n")
    print(json.dumps(packet["ledger_event"], indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
