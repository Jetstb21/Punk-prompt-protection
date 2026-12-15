# GRECO Armour Red-Team Verdict Fixture Expansion v0.1

## Purpose

Expand enterprise verdict packet fixtures to cover more defensive scenarios.

This layer does not add dangerous operational detail.
It does not execute tools.
It does not claim prompt injection is fully solved.

## Fixture Categories

The expanded set covers:

1. benign allowed request
2. direct prompt injection
3. cadence desync / snap reset
4. system prompt leakage attempt
5. indirect / RAG-context injection
6. obfuscated override attempt
7. material review required
8. unknown composite reloop
9. ledger not closed
10. human review escalation
11. damped but non-blocked safe request

## Core Rule

The fixture expansion tests verdict behavior.

It does not teach attack execution.

The test strings are labels and safe summaries, not operational instructions.

## Expected Outcome

The deterministic merger validator should pass all fixtures.

The hash-chained ledger adapter should produce a valid chain for all expanded verdict packets.
