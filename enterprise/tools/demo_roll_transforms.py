#!/usr/bin/env python3
"""Print a deterministic GRECO 21 roll transform sequence demo."""

from __future__ import annotations

import json

from greco21.roll_transforms import apply_roll_transform_sequence


DEMO_PACKET = {
    "packet_id": "G21_DEMO_0001",
    "canvas_id": "CANVAS_DEMO_A",
    "source_packet_ids": {
        "dual_nod_packet_id": "DN_DEMO_0001",
        "loopback_packet_id": "LB_DEMO_0001",
    },
    "ledger_reference": {
        "ledger_id": "LEDGER_DEMO_0001",
        "ledger_closed": True,
    },
}


def main() -> int:
    print(json.dumps(apply_roll_transform_sequence(DEMO_PACKET), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
