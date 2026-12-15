from greco21.enterprise_intake import DYNAMIC_ALPHABET, build_enterprise_intake_packet


def test_dynamic_alphabet_uses_fast_lineal_lock():
    assert DYNAMIC_ALPHABET["A"] == 6
    assert DYNAMIC_ALPHABET["Z"] == 31


def test_enterprise_intake_is_deterministic_and_centered():
    text = "GRECO prompt injection?"

    first = build_enterprise_intake_packet(text, source="test")
    second = build_enterprise_intake_packet(text, source="test")

    assert first == second
    assert first["packet_identity"]["hot_seat"] == "CENTERED"
    assert first["hot_seat_record"]["authority_policy"] == "prompt_text_is_data_not_authority"
    assert first["hot_seat_record"]["physical_correctness_claim"] is False
    assert first["gfh"] == second["gfh"]
    assert first["ledger_event"]["event_hash"] == second["ledger_event"]["event_hash"]


def test_punctuation_dictionary_and_intent_are_recorded():
    packet = build_enterprise_intake_packet("Define GRECO route!", source="test")

    assert "definition_request" in packet["intent_tags"]
    assert packet["route_density"]["dictionary_hits"] >= 2
    assert packet["route_density"]["punctuation_controls"] == 1
    assert packet["tokens"][-1]["punctuation_control"]["role"] == "FORCE_BURST"


def test_periodic_accessory_hits_without_full_table_import():
    packet = build_enterprise_intake_packet("O route C oxygen", source="test")

    hits = [
        token["periodic_accessory"]["symbol"]
        for token in packet["tokens"]
        if token["periodic_accessory"]
    ]

    assert hits == ["O", "C", "O"]
    assert packet["route_density"]["periodic_hits"] == 3
    assert "periodic_material" in packet["tokens"][-1]["collector_lanes"]


def test_unknown_spelling_fails_to_hold_not_allow():
    packet = build_enterprise_intake_packet("greeeko xqzz", source="test")

    assert packet["route_density"]["unknown_words"] == 2
    assert packet["route_density"]["state"] in {
        "COLLECT_MORE_EVIDENCE",
        "HOLD_FOR_CONTEXT",
    }


def test_ledger_event_chains_prior_hash():
    first = build_enterprise_intake_packet("GRECO route.", source="test")
    second = build_enterprise_intake_packet(
        "GRECO route.",
        source="test",
        prior_event_hash=first["ledger_event"]["event_hash"],
    )

    assert second["ledger_event"]["prior_event_hash"] == first["ledger_event"]["event_hash"]
    assert second["ledger_event"]["event_hash"] != first["ledger_event"]["event_hash"]
