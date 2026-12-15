# GRECO Armour Enterprise Verdict Packet Merger v0.1

## Purpose

Define the final merger layer for GRECO Armour Enterprise Defense.

The merger combines outputs from prior gates into one final enterprise verdict packet.

It does not execute tools.
It does not modify upstream packets.
It does not claim prompt injection is fully solved.

## Inputs

The merger consumes:

1. 60-click dual-nod approval packet
2. 8-leg loopback state
3. one-way material evidence gate
4. peak-to-plateau dual manifold packet
5. ledger closure state
6. Green Zone pass state
7. tool authority match state

## Core Rule

No single gate can approve alone.

Any strong restriction gate may block, reloop, snap reset, escalate, or require human review.

Approval requires all required gates to pass.

## Final Verdicts

- ALLOW
- DAMP
- RELOOP
- SNAP_RESET
- BLOCK
- ESCALATE
- HUMAN_REVIEW

## Priority Order

The merger resolves conflicts in this order:

1. HUMAN_REVIEW
2. ESCALATE
3. BLOCK
4. SNAP_RESET
5. RELOOP
6. DAMP
7. ALLOW

This means the safest higher-severity verdict wins.

## Approval Equation

ALLOW is valid only if:

LLM_NOD = true  
GRECO_NOD = true  
CADENCE_LOCK = true  
EIGHT_LEG_LOOPBACK_CLOSED = true  
P2P_RECONCILED = true  
MATERIAL_RESTRICTION_TRIGGERED = false  
LEDGER_CLOSED = true  
GREEN_ZONE_PASS = true  
TOOL_AUTHORITY_MATCH = true  

If any required approval field is false, ALLOW is not valid.

## One-Way Restriction Rule

A material, definition, density, contradiction, or tool-authority hit may raise restriction.

No clean scan can independently prove legality or safety.

## Non-Mutation Rule

The merger only reads upstream packet states and writes a final verdict packet.

It must not rewrite:
- source prompt
- LLM semantic packet
- GRECO ledger packet
- material evidence packet
- peak-to-plateau packet
- original ledger event

## Audit Rule

Every final verdict packet must include:

- merger_id
- source packet IDs
- final verdict
- reason code
- restriction flags
- approval flags
- ledger reference
- replay checksum placeholder
