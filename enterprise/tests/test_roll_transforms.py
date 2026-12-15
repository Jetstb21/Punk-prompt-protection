from copy import deepcopy

from greco21.roll_transforms import (
    apply_roll_transform_sequence,
    diagonal_d_roll,
    short_axis_roll_to_midpoint,
    zela_end_traversal,
)


def sample_packet():
    return {
        "packet_id": "G21_CANVAS_0001",
        "canvas_id": "CANVAS_A",
        "source_packet_ids": {
            "dual_nod_packet_id": "DN_0001",
            "loopback_packet_id": "LB_0001",
        },
        "ledger_reference": {
            "ledger_id": "LEDGER_0001",
            "ledger_closed": True,
        },
        "payload": {
            "mutable_if_copied": ["edge", "corner"],
        },
    }


def assert_symbolic_transform(result, expected_id):
    transform = result["transform"]

    assert transform["id"] == expected_id
    assert transform["type"] == "symbolic_geometry_metadata"
    assert transform["deterministic"] is True
    assert transform["physical_correctness_claim"] is False
    assert transform["closure_degrees"] == 360
    assert transform["equal_opposite_balance"] == {
        "demand": 1,
        "opposite": -1,
        "net": 0,
    }


def test_short_axis_roll_to_midpoint_preserves_identity_and_metadata():
    packet = sample_packet()
    original = deepcopy(packet)

    result = short_axis_roll_to_midpoint(packet)

    assert packet == original
    assert result["packet_identity"] == {
        "packet_id": "G21_CANVAS_0001",
        "canvas_id": "CANVAS_A",
        "source_packet_ids": original["source_packet_ids"],
        "ledger_reference": original["ledger_reference"],
    }
    assert_symbolic_transform(result, "short_axis_roll_to_midpoint")
    assert result["transform"]["axis"] == "short"
    assert result["transform"]["anchors"]["end"] == "canvas_midpoint"
    assert result["transform"]["angular_partition_degrees"] == 180


def test_diagonal_d_roll_is_deterministic_corner_metadata():
    packet = sample_packet()

    first = diagonal_d_roll(packet)
    second = diagonal_d_roll(packet)

    assert first == second
    assert_symbolic_transform(first, "diagonal_d_roll")
    assert first["transform"]["axis"] == "diagonal_D"
    assert first["transform"]["traversal"] == "corner_to_opposite_corner"
    assert first["transform"]["anchors"] == {
        "start": "corner_A",
        "end": "corner_D",
    }
    assert first["transform"]["angular_partition_degrees"] == 90


def test_zela_end_traversal_records_terminal_closure_metadata():
    packet = sample_packet()

    result = zela_end_traversal(packet)

    assert_symbolic_transform(result, "zela_end_traversal")
    assert result["transform"]["axis"] == "ZELA"
    assert result["transform"]["traversal"] == "zeta_edge_line_angle_end"
    assert result["transform"]["anchors"]["end"] == "zela_terminal_end"
    assert result["transform"]["angular_partition_degrees"] == 360


def test_explicit_packet_identity_is_preserved_without_aliasing():
    packet = {
        "packet_identity": {
            "packet_id": "EXPLICIT_0001",
            "lineage": ["root", "canvas"],
        },
        "packet_id": "IGNORED_WHEN_EXPLICIT_IDENTITY_EXISTS",
    }

    result = short_axis_roll_to_midpoint(packet)
    packet["packet_identity"]["lineage"].append("mutated_after_transform")

    assert result["packet_identity"] == {
        "packet_id": "EXPLICIT_0001",
        "lineage": ["root", "canvas"],
    }


def test_apply_roll_transform_sequence_builds_single_intake_record():
    packet = sample_packet()

    result = apply_roll_transform_sequence(packet)
    record = result["canvas_verification_record"]

    assert result["packet_identity"]["packet_id"] == "G21_CANVAS_0001"
    assert record["id"] == "greco21_roll_transform_sequence"
    assert record["type"] == "symbolic_canvas_verification_metadata"
    assert record["deterministic"] is True
    assert record["physical_correctness_claim"] is False
    assert record["transform_count"] == 3
    assert [transform["id"] for transform in record["transforms"]] == [
        "short_axis_roll_to_midpoint",
        "diagonal_d_roll",
        "zela_end_traversal",
    ]
