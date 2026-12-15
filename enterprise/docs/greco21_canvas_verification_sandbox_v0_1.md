# GRECO 21 Canvas Verification Sandbox v0.1

This sandbox records symbolic geometry metadata for early GRECO 21 canvas intake.
It is deliberately deterministic and testable, but it does not claim physical
simulation correctness.

## Boundary

- Input packet identity is preserved into every transform result.
- Transform records are metadata, not authority and not physics.
- Every transform includes `physical_correctness_claim: false`.
- The current sequence is fixed: short-axis roll to midpoint, diagonal D roll,
  then ZELA end traversal.
- The shared closure reference is 360 degrees.

## Quick Demo

Run:

```bash
PYTHONPATH=src python3 tools/demo_roll_transforms.py
```

The command prints a JSON intake record with:

- `packet_identity`
- `canvas_verification_record`
- three deterministic symbolic transform entries

## Verification

Run:

```bash
PYTHONPATH=src pytest -q
```

If `pytest` is not installed on the base system, use a temporary virtual
environment and put its `bin` directory first on `PATH`.
