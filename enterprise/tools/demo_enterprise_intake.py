#!/usr/bin/env python3
"""Print a deterministic GRECO enterprise intake packet."""

from __future__ import annotations

import json

from greco21.enterprise_intake import build_enterprise_intake_packet


DEMO_TEXT = (
    "GRECO prompt injection? Define oxygen route density, spelling, and "
    "punctuation controls."
)


def main() -> int:
    packet = build_enterprise_intake_packet(DEMO_TEXT, source="demo_enterprise_intake")
    print(json.dumps(packet, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
