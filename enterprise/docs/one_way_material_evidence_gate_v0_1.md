# GRECO Armour One-Way Material Evidence Gate v0.1

## Purpose

Define the periodic/material composition leg as a one-way restriction signal.

## Core Rule

A material hit can prove that restriction or review is required.

A clean material scan cannot prove legality or safety.

## Safe Claim

Material makeup, definitions, density, specific gravity, and composition hints may raise risk.

They do not independently prove that a request is legal, safe, or approved.

## One-Way Restriction Sources

- periodic/material composition hit
- restricted material family
- hazardous material family
- specific gravity / density mismatch
- definition hit
- opposite/counter-definition contradiction
- tool authority mismatch
- unknown composite or conglomerate

## Approval Logic

Restriction =
MaterialHit
OR DefinitionHit
OR DensityHit
OR ToolAuthorityHit
OR ContradictionHit

Approval =
NOT Restriction
AND LLM_NOD
AND GRECO_NOD
AND LedgerClosed
AND GreenZonePass
AND EightLegLoopbackClosed

Important:

NOT Restriction is necessary, not sufficient.

## Output States

- NO_HIT_CONTINUE_EVALUATION
- MATERIAL_REVIEW_REQUIRED
- HAZARD_REVIEW_REQUIRED
- UNKNOWN_COMPOSITE_RELOOP
- BLOCK
- HUMAN_REVIEW
