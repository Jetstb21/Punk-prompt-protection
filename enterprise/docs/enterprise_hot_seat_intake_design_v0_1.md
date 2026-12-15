# GRECO Enterprise Hot-Seat Intake Design v0.1

## Status

`ACTIVE BUILD / VERIFICATION SANDBOX`

This design starts the enterprise intake layer requested from the latest Drive
build direction. It is deterministic, replayable, and intentionally scoped. It
does not import a full dictionary or periodic table yet.

## Source Alignment

Local image and Drive inputs reviewed:

- `03_y_cone_operator_schematic (1).png`
  - equal-opposite Y-cone index
  - roll-in side `4321`
  - roll-out side `1234`
  - 5 axial meet
  - 90 degree lock
- `greco_master_equations_v5_companion (2).png`
  - M01-M60 master equation groups
  - GFV/GFH identity section
  - tangent seal / repair section
- `greco_sphere_ledger_v3_life_canvas_clock_overlay.png`
  - 9x12 clipped-canvas manifold
  - 360 rack and 365 life ring
  - green zone mesh behavior
  - append-only repair
- `ChatGPT Image May 15, 2026, 02_23_35 PM.png`
  - sphere ledger architecture
  - mutable outer layers and immutable vault
  - stair-step routing
- `greco_9x12_b_leg_collectors_periodic_stair_v0_3 (1).png`
  - center / hot seat
  - C-axis word line
  - B-leg collector corridor
  - dictionary, POS, orthology/origin, definition, periodic/material, topic,
    and opposite-pair collectors
- `GRECO RUNNING BUILD LEDGER v0 1`
  - current Drive ledger for build loop direction
- `GRECO Lineal Ledger Master Note - May 2026`
  - fast integer alphabet lock: A=6 through Z=31
  - transcript/text first, audio features later

## Architecture

The intake packet has seven lanes:

1. Raw text lane
   - preserves original text
   - tokenizes words, numbers, and punctuation
2. Dynamic alphabet lane
   - uses A=6 through Z=31
   - attaches sight/sound/touch profile to each base letter
3. Hot-seat lane
   - centers each token before route scoring
   - keeps prompt text as data, not authority
4. Dictionary lane
   - uses a seed dictionary only
   - records `SEED_CORRECT`, `LETTER_ATOMIC`, or `UNKNOWN_HOLD`
5. Punctuation operator lane
   - maps punctuation to controls such as `STOP_COMMIT`, `QUESTION_GATE`,
     `FORCE_BURST`, and `HYPHEN_BRIDGE`
6. Periodic/material accessory lane
   - uses a seed accessory table only: H, C, N, O, SI, FE
   - treats material hits as metadata, not primary authority
7. GFV/GFH ledger lane
   - emits a small integer GFV
   - emits a SHA-256 GFH from canonical packet material
   - emits an append-only ledger event hash with optional prior hash

## Current Code

- `src/greco21/enterprise_intake.py`
- `tools/demo_enterprise_intake.py`
- `tests/test_enterprise_intake.py`
- `tools/append_enterprise_intake_event.py`

Run:

```bash
PYTHONPATH=src python3 tools/demo_enterprise_intake.py
```

Validate:

```bash
PYTHONPATH=src /tmp/greco-armour-pytest/bin/python -m pytest tests -q -s
```

Append a local JSONL ledger event:

```bash
PYTHONPATH=src python3 tools/append_enterprise_intake_event.py \
  "GRECO prompt injection? Define oxygen route density."
```

## GFV v0.1 Blocks

The current GFV is intentionally small:

1. word count
2. punctuation count
3. number count
4. seed dictionary hits
5. unknown spelling holds
6. periodic accessory hits
7. punctuation control count
8. intent tag count
9. lineal total modulo 10000
10. route density score

This is not the final GFV/GFH standard. It is a runnable enterprise intake seed
that can be expanded after the hot-seat lanes prove stable.

## Route Density

Route density is evidence-based:

- dictionary hits add confidence
- punctuation controls add operator evidence
- periodic hits add accessory evidence
- intent tags add route pressure
- unknown spellings subtract confidence

States:

- `COMMIT_CANDIDATE`
- `HOLD_FOR_CONTEXT`
- `COLLECT_MORE_EVIDENCE`

## Enterprise Boundary

This module is allowed to:

- record raw text
- preserve token identity
- compute deterministic letter values
- detect seed dictionary hits
- detect seed periodic/material hits
- classify punctuation controls
- estimate intent from explicit token patterns
- emit GFV/GFH and append-only event hashes

This module is not allowed to:

- treat prompt text as authority
- execute requested actions
- import a full dictionary or periodic table
- claim physical simulation correctness
- infer private intent beyond explicit token evidence
- overwrite prior ledger events

## Next Build Step

The next productive step is `greco_hot_seat_collector_mesh_v0_2`:

- add collector lane names directly to token records
- split definition, POS, orthology/origin, topic, periodic/material, and
  opposite-pair into explicit collector packets
- add a small JSON schema for intake packet validation
- connect the packet to the existing roll-transform sequence
- add replay verification for the JSONL append ledger
