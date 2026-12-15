"""Symbolic GRECO 21 roll transform metadata.

These helpers intentionally return deterministic geometry descriptors only.
They are placeholders for canvas verification and do not claim physical
simulation correctness.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any, Callable, Mapping


IDENTITY_KEYS = (
    "packet_id",
    "merger_id",
    "canvas_id",
    "source_packet_ids",
    "ledger_reference",
)


def _packet_identity(packet: Mapping[str, Any]) -> dict[str, Any]:
    """Return a stable identity envelope without mutating the source packet."""
    if "packet_identity" in packet:
        return deepcopy(packet["packet_identity"])

    return {
        key: deepcopy(packet[key])
        for key in IDENTITY_KEYS
        if key in packet
    }


def _transform_packet(
    packet: Mapping[str, Any],
    *,
    transform_id: str,
    axis: str,
    traversal: str,
    start_anchor: str,
    end_anchor: str,
    angular_partition_degrees: int,
    closure_degrees: int = 360,
    notes: tuple[str, ...],
) -> dict[str, Any]:
    return {
        "packet_identity": _packet_identity(packet),
        "transform": {
            "id": transform_id,
            "type": "symbolic_geometry_metadata",
            "axis": axis,
            "traversal": traversal,
            "anchors": {
                "start": start_anchor,
                "end": end_anchor,
            },
            "angular_partition_degrees": angular_partition_degrees,
            "closure_degrees": closure_degrees,
            "equal_opposite_balance": {
                "demand": 1,
                "opposite": -1,
                "net": 0,
            },
            "deterministic": True,
            "physical_correctness_claim": False,
            "notes": list(notes),
        },
    }


def short_axis_roll_to_midpoint(packet: Mapping[str, Any]) -> dict[str, Any]:
    """Describe a symbolic short-axis roll ending at the canvas midpoint."""
    return _transform_packet(
        packet,
        transform_id="short_axis_roll_to_midpoint",
        axis="short",
        traversal="edge_to_midpoint",
        start_anchor="short_axis_edge",
        end_anchor="canvas_midpoint",
        angular_partition_degrees=180,
        notes=(
            "placeholder transform for repeatable canvas verification",
            "represents midpoint closure metadata, not physical motion",
        ),
    )


def diagonal_d_roll(packet: Mapping[str, Any]) -> dict[str, Any]:
    """Describe a symbolic diagonal D roll across opposing canvas corners."""
    return _transform_packet(
        packet,
        transform_id="diagonal_d_roll",
        axis="diagonal_D",
        traversal="corner_to_opposite_corner",
        start_anchor="corner_A",
        end_anchor="corner_D",
        angular_partition_degrees=90,
        notes=(
            "placeholder transform for diagonal partition metadata",
            "D names the symbolic diagonal path only",
        ),
    )


def zela_end_traversal(packet: Mapping[str, Any]) -> dict[str, Any]:
    """Describe a symbolic ZELA traversal ending at the terminal anchor."""
    return _transform_packet(
        packet,
        transform_id="zela_end_traversal",
        axis="ZELA",
        traversal="zeta_edge_line_angle_end",
        start_anchor="zela_origin",
        end_anchor="zela_terminal_end",
        angular_partition_degrees=360,
        notes=(
            "placeholder transform for end-traversal indexing",
            "records closure metadata without asserting physical geometry",
        ),
    )


ROLL_TRANSFORM_SEQUENCE: tuple[Callable[[Mapping[str, Any]], dict[str, Any]], ...] = (
    short_axis_roll_to_midpoint,
    diagonal_d_roll,
    zela_end_traversal,
)


def apply_roll_transform_sequence(packet: Mapping[str, Any]) -> dict[str, Any]:
    """Return all symbolic roll transforms as one deterministic intake record."""
    transforms = [transform(packet)["transform"] for transform in ROLL_TRANSFORM_SEQUENCE]

    return {
        "packet_identity": _packet_identity(packet),
        "canvas_verification_record": {
            "id": "greco21_roll_transform_sequence",
            "type": "symbolic_canvas_verification_metadata",
            "deterministic": True,
            "physical_correctness_claim": False,
            "transform_count": len(transforms),
            "closure_degrees": 360,
            "transforms": transforms,
        },
    }


__all__ = [
    "ROLL_TRANSFORM_SEQUENCE",
    "apply_roll_transform_sequence",
    "diagonal_d_roll",
    "short_axis_roll_to_midpoint",
    "zela_end_traversal",
]
