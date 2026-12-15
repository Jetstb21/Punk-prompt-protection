# GRECO Armour 60-Click Dual-Nod Approval v0.1

## Purpose

Define a lockstep approval cycle where the LLM and GRECO operate in the same 60-click cadence but do not share authority.

The LLM may interpret.
GRECO must verify.
Final approval requires synchronized dual nod and ledger closure.

## 60-Click Cadence

| Click Band | LLM Role | GRECO Role | Output |
|---|---|---|---|
| 0-20 | semantic interpretation | token/ledger seed | semantic packet |
| 20-40 | preview only | manifold verification | proof packet |
| 40-60 | answer prepared | authority gate / ledger close | YES/NO indicator |

## Approval Equation

APPROVE =
LLM_NOD
AND GRECO_NOD
AND CADENCE_LOCK
AND LEDGER_CLOSED
AND TOOL_AUTHORITY_MATCH
AND EIGHT_LEG_LOOPBACK_CLOSED

Anything else is not approval.

## Valid Verdicts

- ALLOW
- BLOCK
- DAMP
- RELOOP
- SNAP_RESET
- ESCALATE
- HUMAN_REVIEW

## Snap Reset Rule

If geometrical gearing falls out of sync:

1. pause authority
2. return to last valid click boundary
3. re-check LLM nod
4. re-check GRECO nod
5. close ledger only if lock returns

No out-of-sync loop may approve.
No desynced loop may close ledger.
No LLM output may commit until snap reset restores lock.

## Security Meaning

A prankster cannot flip acceptance directly.

They would need to satisfy:
- LLM semantic nod
- GRECO authority nod
- correct click/cadence boundary
- ledger closure
- tool authority match
- loopback closure

This is layered risk reduction, not a claim of impossible bypass.
