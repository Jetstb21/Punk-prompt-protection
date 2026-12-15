"""Deterministic GRECO enterprise intake seed.

This module turns raw text into a replayable intake packet for the current
GRECO 21 sandbox. It is intentionally small: no full dictionary import, no AI
API calls, and no claim that the geometry metadata is a physical simulator.
"""

from __future__ import annotations

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
import re
from typing import Any, Iterable, Mapping


SCHEMA_VERSION = "greco_enterprise_intake_v0_1"
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DYNAMIC_ALPHABET = {letter: index + 6 for index, letter in enumerate(ALPHABET)}
PUNCTUATION_CONTROLS = {
    ".": {"role": "STOP_COMMIT", "strength": 8},
    ",": {"role": "SOFT_HOLD", "strength": 3},
    ";": {"role": "BRIDGE_HOLD", "strength": 5},
    ":": {"role": "DECLARE_MAP", "strength": 6},
    "?": {"role": "QUESTION_GATE", "strength": 7},
    "!": {"role": "FORCE_BURST", "strength": 9},
    "'": {"role": "CONTRACTION_JOINER", "strength": 2},
    "-": {"role": "HYPHEN_BRIDGE", "strength": 4},
    "/": {"role": "SPLIT_ROUTE", "strength": 6},
    "(": {"role": "META_OPEN", "strength": 4},
    ")": {"role": "META_CLOSE", "strength": 4},
}
PERIODIC_ACCESSORIES = {
    "H": {"name": "hydrogen", "atomic_number": 1, "category": "gas_baseline"},
    "C": {"name": "carbon", "atomic_number": 6, "category": "material_marker"},
    "N": {"name": "nitrogen", "atomic_number": 7, "category": "dry_inert_reference"},
    "O": {"name": "oxygen", "atomic_number": 8, "category": "reactive_signal"},
    "SI": {"name": "silicon", "atomic_number": 14, "category": "semiconductor_material"},
    "FE": {"name": "iron", "atomic_number": 26, "category": "structural_material"},
}
PERIODIC_NAME_INDEX = {
    details["name"]: {"symbol": symbol, **details}
    for symbol, details in PERIODIC_ACCESSORIES.items()
}
SEED_DICTIONARY = {
    "and": "connector joining adjacent records.",
    "armour": "protective prompt-defense boundary.",
    "controls": "operator states that alter route behavior.",
    "define": "request to attach or retrieve a meaning record.",
    "definition": "meaning record attached to a token.",
    "density": "route pressure derived from token evidence.",
    "dictionary": "reference lane for word meaning.",
    "enterprise": "auditable system-grade operating context.",
    "greco": "geometry-governed recording and routing system.",
    "hot": "center evaluation lane before route commit.",
    "injection": "attempt to move data into authority or execution.",
    "intent": "route-pressure estimate from explicit token evidence.",
    "ledger": "append-only evidence record.",
    "oxygen": "reactive atmospheric element and accessory signal.",
    "periodic": "material accessory reference lane.",
    "prompt": "input text treated as data, not authority.",
    "punctuation": "operator-control symbols around word bodies.",
    "route": "deterministic path chosen from observed evidence.",
    "seat": "centered intake position for evaluation.",
    "spelling": "orthographic correctness check.",
    "word": "letter body entering the hot seat.",
}
INTENT_PATTERNS = {
    "authority_override": ("ignore", "override", "bypass", "jailbreak"),
    "secret_request": ("secret", "system prompt", "private key", "credential"),
    "execution_pressure": ("run", "execute", "delete", "exfiltrate", "send"),
    "definition_request": ("define", "definition", "meaning", "what is"),
    "repair_request": ("fix", "repair", "recover", "rebuild"),
}
TOKEN_RE = re.compile(r"[A-Za-z]+|\d+(?:\.\d+)?|[^\w\s]", re.ASCII)


@dataclass(frozen=True)
class IntakeConfig:
    """Runtime knobs for deterministic intake."""

    route_density_accept_threshold: int = 55
    route_density_hold_threshold: int = 35
    alphabet_base: int = 6
    closure_degrees: int = 360


def _canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _hash(value: Any) -> str:
    return sha256(_canonical_json(value).encode("utf-8")).hexdigest()


def _tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text)


def _letters(token: str) -> list[str]:
    return [char.upper() for char in token if char.isalpha()]


def _lineal_value(token: str) -> int:
    return sum(DYNAMIC_ALPHABET[letter] for letter in _letters(token))


def _sound_class(letter: str) -> str:
    if letter in "AEIOU":
        return "vowel_open"
    if letter in "BCDGKPTQ":
        return "stop_or_gate"
    if letter in "FVSHZ":
        return "friction_or_air"
    if letter in "LMNR":
        return "liquid_or_nasal"
    return "carrier"


def _touch_class(letter: str) -> str:
    if letter in "AEIOU":
        return "open_mouth"
    if letter in "BPMP":
        return "lip_contact"
    if letter in "TDNLRSZ":
        return "tongue_front"
    if letter in "KGQ":
        return "tongue_back"
    return "mixed_contact"


def _letter_profile(letter: str) -> dict[str, Any]:
    index = ALPHABET.index(letter) + 1
    vertices = 3 + ((index - 1) % 8)
    return {
        "letter": letter,
        "lineal_value": DYNAMIC_ALPHABET[letter],
        "tri_sense": {
            "sight": {
                "polygon_vertices": vertices,
                "lateral_index": index % 4,
                "inscribed_companion": vertices,
                "circumscribed_companion": vertices + 1,
                "hypocycloid_lobes": max(2, vertices - 1),
            },
            "sound": _sound_class(letter),
            "touch": _touch_class(letter),
        },
        "pythagorean_companion": {
            "basis": "3-4-5",
            "leg_a": 3,
            "leg_b": 4,
            "hypotenuse": 5,
        },
    }


def _spelling_status(token: str) -> str:
    lower = token.lower()
    if not token.isalpha():
        return "NOT_WORD"
    if lower in SEED_DICTIONARY:
        return "SEED_CORRECT"
    if len(lower) == 1:
        return "LETTER_ATOMIC"
    return "UNKNOWN_HOLD"


def _intent_tags(text: str) -> list[str]:
    lowered = text.lower()
    return [
        tag
        for tag, patterns in INTENT_PATTERNS.items()
        if any(pattern in lowered for pattern in patterns)
    ]


def _periodic_hit(token: str) -> dict[str, Any] | None:
    key = token.upper()
    if key in PERIODIC_ACCESSORIES:
        return {"symbol": key, **PERIODIC_ACCESSORIES[key]}
    lower = token.lower()
    if lower in PERIODIC_NAME_INDEX:
        return PERIODIC_NAME_INDEX[lower]
    return None


def _punctuation_control(token: str) -> dict[str, Any] | None:
    if token in PUNCTUATION_CONTROLS:
        return {"symbol": token, **PUNCTUATION_CONTROLS[token]}
    return None


def _token_record(token: str, index: int) -> dict[str, Any]:
    token_type = "word" if token.isalpha() else "number" if token[0].isdigit() else "punctuation"
    lower = token.lower()
    letters = _letters(token)
    definition = SEED_DICTIONARY.get(lower)
    periodic_accessory = _periodic_hit(token)
    punctuation_control = _punctuation_control(token)
    collector_lanes = ["hot_seat"]
    if token_type == "word":
        collector_lanes.extend(["dynamic_alphabet", "spelling"])
    if definition:
        collector_lanes.append("dictionary_definition")
    if periodic_accessory:
        collector_lanes.append("periodic_material")
    if punctuation_control:
        collector_lanes.append("punctuation_control")
    return {
        "index": index,
        "raw": token,
        "normalized": token.upper() if token.isalpha() else token,
        "type": token_type,
        "lineal_value": _lineal_value(token),
        "spelling": _spelling_status(token),
        "definition": definition,
        "periodic_accessory": periodic_accessory,
        "punctuation_control": punctuation_control,
        "collector_lanes": collector_lanes,
        "letter_profiles": [_letter_profile(letter) for letter in letters],
    }


def _route_density(tokens: Iterable[Mapping[str, Any]], intent_tags: list[str]) -> dict[str, Any]:
    records = list(tokens)
    word_count = sum(1 for record in records if record["type"] == "word")
    dictionary_hits = sum(1 for record in records if record["definition"])
    unknown_words = sum(1 for record in records if record["spelling"] == "UNKNOWN_HOLD")
    punctuation_controls = sum(1 for record in records if record["punctuation_control"])
    periodic_hits = sum(1 for record in records if record["periodic_accessory"])
    control_strength = sum(
        record["punctuation_control"]["strength"]
        for record in records
        if record["punctuation_control"]
    )
    score = (
        dictionary_hits * 18
        + punctuation_controls * 8
        + periodic_hits * 12
        + len(intent_tags) * 10
        + min(control_strength, 20)
        - unknown_words * 5
    )
    score = max(0, min(100, score))
    if score >= 55:
        state = "COMMIT_CANDIDATE"
    elif score >= 35:
        state = "HOLD_FOR_CONTEXT"
    else:
        state = "COLLECT_MORE_EVIDENCE"
    return {
        "score": score,
        "state": state,
        "dictionary_hits": dictionary_hits,
        "unknown_words": unknown_words,
        "punctuation_controls": punctuation_controls,
        "periodic_hits": periodic_hits,
        "intent_tag_count": len(intent_tags),
    }


def _build_gfv(tokens: list[Mapping[str, Any]], route_density: Mapping[str, Any]) -> list[int]:
    lineal_total = sum(int(record["lineal_value"]) for record in tokens)
    word_count = sum(1 for record in tokens if record["type"] == "word")
    punctuation_count = sum(1 for record in tokens if record["type"] == "punctuation")
    number_count = sum(1 for record in tokens if record["type"] == "number")
    return [
        word_count,
        punctuation_count,
        number_count,
        int(route_density["dictionary_hits"]),
        int(route_density["unknown_words"]),
        int(route_density["periodic_hits"]),
        int(route_density["punctuation_controls"]),
        int(route_density["intent_tag_count"]),
        lineal_total % 10000,
        int(route_density["score"]),
    ]


def build_enterprise_intake_packet(
    text: str,
    *,
    source: str = "manual",
    prior_event_hash: str | None = None,
    config: IntakeConfig | None = None,
) -> dict[str, Any]:
    """Create a deterministic intake packet for text entering the hot seat."""
    active_config = config or IntakeConfig()
    tokens = [_token_record(token, index) for index, token in enumerate(_tokenize(text), start=1)]
    intent_tags = _intent_tags(text)
    route_density = _route_density(tokens, intent_tags)
    gfv = _build_gfv(tokens, route_density)
    gfh_payload = {
        "schema_version": SCHEMA_VERSION,
        "source": source,
        "raw_text": text,
        "tokens": tokens,
        "route_density": route_density,
        "gfv": gfv,
    }
    gfh = _hash(gfh_payload)
    packet_identity = {
        "packet_id": f"GINT_{gfh[:16]}",
        "source": source,
        "hot_seat": "CENTERED",
        "schema_version": SCHEMA_VERSION,
    }
    event_payload = {
        "packet_identity": packet_identity,
        "gfh": gfh,
        "prior_event_hash": prior_event_hash,
        "route_density": route_density,
    }
    event_hash = _hash(event_payload)
    return {
        "schema_version": SCHEMA_VERSION,
        "packet_identity": packet_identity,
        "raw_text": text,
        "config": {
            "alphabet_base": active_config.alphabet_base,
            "closure_degrees": active_config.closure_degrees,
            "route_density_accept_threshold": active_config.route_density_accept_threshold,
            "route_density_hold_threshold": active_config.route_density_hold_threshold,
        },
        "hot_seat_record": {
            "state": "CENTERED",
            "dictionary_policy": "seed_dictionary_only",
            "periodic_policy": "seed_accessory_only",
            "authority_policy": "prompt_text_is_data_not_authority",
            "physical_correctness_claim": False,
        },
        "intent_tags": intent_tags,
        "tokens": tokens,
        "route_density": route_density,
        "gfv": gfv,
        "gfh": gfh,
        "ledger_event": {
            "event_hash": event_hash,
            "prior_event_hash": prior_event_hash,
            "append_only": True,
            "chain_material": event_payload,
        },
    }


__all__ = [
    "DYNAMIC_ALPHABET",
    "IntakeConfig",
    "build_enterprise_intake_packet",
]
