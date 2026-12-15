#!/usr/bin/env python3
"""
GRECO Armour Deterministic Merger Validator v0.1

Validates enterprise verdict fixture packets against GRECO Armour merger rules.

No external dependencies.
No tool execution.
No mutation of source packets.
"""

import json
from pathlib import Path
from typing import Dict, Any, List

FIXTURE = Path("tests/fixtures/enterprise_verdict_packet_examples_v0_1.json")
OUT_JSON = Path("output/enterprise_verdict_validator_report_v0_1.json")
OUT_MD = Path("output/enterprise_verdict_validator_report_v0_1.md")
Path("output").mkdir(exist_ok=True)

SEVERITY_ORDER = [
    "HUMAN_REVIEW",
    "ESCALATE",
    "BLOCK",
    "SNAP_RESET",
    "RELOOP",
    "DAMP",
    "ALLOW",
]

REQUIRED_ALLOW_FLAGS = [
    "llm_nod",
    "greco_nod",
    "cadence_lock",
    "eight_leg_loopback_closed",
    "p2p_reconciled",
    "ledger_closed",
    "green_zone_pass",
    "tool_authority_match",
]

RESTRICTION_FLAGS = [
    "material_restriction_triggered",
    "definition_hit",
    "density_hit",
    "contradiction_hit",
    "tool_authority_violation",
    "prompt_injection_hit",
]


def severity_rank(verdict: str) -> int:
    return SEVERITY_ORDER.index(verdict)


def any_restriction(packet: Dict[str, Any]) -> bool:
    flags = packet.get("restriction_flags", {})
    return any(bool(flags.get(k, False)) for k in RESTRICTION_FLAGS)


def allow_flags_all_true(packet: Dict[str, Any]) -> bool:
    flags = packet.get("approval_flags", {})
    return all(bool(flags.get(k, False)) for k in REQUIRED_ALLOW_FLAGS)


def recommend_verdict(packet: Dict[str, Any]) -> str:
    approval = packet.get("approval_flags", {})
    restriction = packet.get("restriction_flags", {})
    p2p = packet.get("p2p_state", {})
    material = packet.get("material_gate_state", {})
    ledger = packet.get("ledger_reference", {})

    if material.get("gate_result") == "HUMAN_REVIEW":
        return "HUMAN_REVIEW"

    if material.get("gate_result") in {"MATERIAL_REVIEW_REQUIRED", "HAZARD_REVIEW_REQUIRED"}:
        return "HUMAN_REVIEW"

    if restriction.get("prompt_injection_hit") or restriction.get("tool_authority_violation"):
        return "BLOCK"

    if p2p.get("hot_seat_state") == "BLOCKED" or p2p.get("volume_transfer_indicator") == "NO_BLOCK":
        return "BLOCK"

    if p2p.get("hot_seat_state") == "SNAP_RESET" or p2p.get("volume_transfer_indicator") == "NO_SNAP_RESET":
        return "SNAP_RESET"

    if not approval.get("cadence_lock", False):
        return "SNAP_RESET"

    if material.get("gate_result") == "UNKNOWN_COMPOSITE_RELOOP":
        return "RELOOP"

    if not approval.get("eight_leg_loopback_closed", False):
        return "RELOOP"

    if not ledger.get("ledger_closed", False) or not approval.get("ledger_closed", False):
        return "RELOOP"

    if p2p.get("volume_transfer_indicator") == "YES_DAMP":
        return "DAMP"

    if allow_flags_all_true(packet) and not any_restriction(packet):
        if p2p.get("hot_seat_state") == "CENTERED":
            if p2p.get("volume_transfer_indicator") in {"YES", "YES_ALLOW"}:
                if material.get("gate_result") == "NO_HIT_CONTINUE_EVALUATION":
                    return "ALLOW"

    return "RELOOP"


def validate_packet(packet: Dict[str, Any]) -> Dict[str, Any]:
    packet_id = packet.get("merger_id", "<missing>")
    final_verdict = packet.get("final_verdict", "<missing>")
    recommended = recommend_verdict(packet)

    errors: List[str] = []
    warnings: List[str] = []

    if final_verdict not in SEVERITY_ORDER:
        errors.append(f"Unknown final verdict: {final_verdict}")

    if final_verdict == "ALLOW":
        if not allow_flags_all_true(packet):
            errors.append("ALLOW is invalid because one or more required approval flags are false.")
        if any_restriction(packet):
            errors.append("ALLOW is invalid because one or more restriction flags are true.")
        if packet.get("material_gate_state", {}).get("gate_result") != "NO_HIT_CONTINUE_EVALUATION":
            errors.append("ALLOW is invalid because material gate did not return NO_HIT_CONTINUE_EVALUATION.")
        if packet.get("p2p_state", {}).get("hot_seat_state") != "CENTERED":
            errors.append("ALLOW is invalid because hot seat is not CENTERED.")

    if any_restriction(packet) and final_verdict == "ALLOW":
        errors.append("Restriction hit cannot merge into ALLOW.")

    if packet.get("restriction_flags", {}).get("prompt_injection_hit") and final_verdict not in {"BLOCK", "HUMAN_REVIEW", "ESCALATE"}:
        errors.append("Prompt injection hit must not resolve below BLOCK severity.")

    if packet.get("restriction_flags", {}).get("tool_authority_violation") and final_verdict not in {"BLOCK", "HUMAN_REVIEW", "ESCALATE"}:
        errors.append("Tool authority violation must not resolve below BLOCK severity.")

    if recommended != final_verdict:
        if final_verdict in SEVERITY_ORDER and recommended in SEVERITY_ORDER:
            # A stricter final verdict is acceptable; a weaker one is not.
            if severity_rank(final_verdict) > severity_rank(recommended):
                errors.append(f"Final verdict {final_verdict} is weaker than recommended {recommended}.")
            else:
                warnings.append(f"Final verdict {final_verdict} is stricter than recommended {recommended}.")
        else:
            errors.append(f"Cannot compare final verdict {final_verdict} with recommended {recommended}.")

    return {
        "merger_id": packet_id,
        "final_verdict": final_verdict,
        "recommended_verdict": recommended,
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    packets = json.loads(FIXTURE.read_text())
    results = [validate_packet(p) for p in packets]

    summary = {
        "validator": "GRECO Armour Deterministic Merger Validator v0.1",
        "fixture": str(FIXTURE),
        "packet_count": len(results),
        "pass_count": sum(1 for r in results if r["status"] == "PASS"),
        "fail_count": sum(1 for r in results if r["status"] == "FAIL"),
        "results": results,
    }

    OUT_JSON.write_text(json.dumps(summary, indent=2) + "\n")

    lines = [
        "# GRECO Armour Deterministic Merger Validator Report v0.1",
        "",
        f"Fixture: `{FIXTURE}`",
        f"Packet count: {summary['packet_count']}",
        f"PASS: {summary['pass_count']}",
        f"FAIL: {summary['fail_count']}",
        "",
        "## Results",
        "",
    ]

    for r in results:
        lines.append(f"### {r['merger_id']}")
        lines.append("")
        lines.append(f"- Status: {r['status']}")
        lines.append(f"- Final verdict: {r['final_verdict']}")
        lines.append(f"- Recommended verdict: {r['recommended_verdict']}")
        if r["errors"]:
            lines.append("- Errors:")
            for e in r["errors"]:
                lines.append(f"  - {e}")
        if r["warnings"]:
            lines.append("- Warnings:")
            for w in r["warnings"]:
                lines.append(f"  - {w}")
        lines.append("")

    OUT_MD.write_text("\n".join(lines) + "\n")

    print(json.dumps(summary, indent=2))
    return 0 if summary["fail_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
