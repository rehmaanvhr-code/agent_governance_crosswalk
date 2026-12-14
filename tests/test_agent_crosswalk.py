import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import agent_crosswalk as ac


def test_every_control_maps_every_framework():
    spec = ac.load_spec()
    fws = set(spec["frameworks"].keys())
    for control in spec["controls"]:
        assert set(control["map"].keys()) == fws
        for entry in control["map"].values():
            assert entry["level"] in ac.LEVEL_SCORE


def test_silent_entries_have_no_reference():
    spec = ac.load_spec()
    for control in spec["controls"]:
        for entry in control["map"].values():
            if entry["level"] == "silent":
                assert entry["ref"] == ""


def test_simple_agent_gets_fewer_controls():
    spec = ac.load_spec()
    simple = {"name": "a"}
    full = {"name": "b", "delegates": True, "memory": True, "multi_agent": True,
            "user_facing": True, "third_party_tools": True, "acts_externally": True}
    n_simple = ac.controls_for_case(simple, spec)["control_id"].nunique()
    n_full = ac.controls_for_case(full, spec)["control_id"].nunique()
    assert n_simple < n_full
    assert n_full == len(spec["controls"])


def test_delegation_control_needs_delegation():
    spec = ac.load_spec()
    table = ac.controls_for_case({"name": "a", "delegates": False}, spec)
    assert "delegation_control" not in table["control_id"].values
