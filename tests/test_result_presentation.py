"""Summary presentation keeps the actual recorded clocks and evidence states."""
from copy import deepcopy
import json
from pathlib import Path

import pytest

from backend.services.behavior_report import _summary_html, _response_timing, display_number, outcome_html

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "frontend/tests/fixtures/pedestrian-summary.json").read_text(encoding="utf-8"))


def report():
    return {"behavior_analysis": deepcopy(FIXTURE["analysis"]), "record": {
        "simulation": {"scenario": deepcopy(FIXTURE["scenario"])},
        "result": {"metrics": deepcopy(FIXTURE["analysis"]["stored_safety_metrics"])}}}


@pytest.mark.parametrize("value,expected", [(None, "Not measured"), (0, "0"), (.9, "0.9"), (.95, "0.95"), (.05, "0.05"), (.4724232, "0.47"), (8.000000000000036, "8"), (.0004, "<0.01")])
def test_display_rounding_preserves_zero_and_missing_values(value, expected):
    assert display_number(value) == expected


def test_real_pedestrian_summary_groups_the_two_clocks_and_keeps_only_distinct_changes():
    body = report()
    before = deepcopy(body)
    html = _summary_html(body)
    assert html.count("class='response-summary-event'") == FIXTURE["expected"]["primary_event_count"]
    for label, timing in zip(FIXTURE["expected"]["response_labels"], FIXTURE["expected"]["response_timings"]):
        assert label in html and timing in html
    assert "Proposed braking" not in html
    assert "No response observed" not in html
    assert "0.900" not in html and "0.950" not in html
    assert body == before
    facts = outcome_html(body)
    assert "0.47" in facts and ">8 <small>m/s²" in facts
    assert "Minimum recorded TTC" not in facts and "Traffic violations" not in facts


def test_later_and_other_actor_thresholds_are_still_relevant():
    body = report()
    hazard = body["behavior_analysis"]["events"][1]
    hazard["anchor"]["time_s"] = 8
    assert _summary_html(body).count("class='response-summary-event'") == 2
    hazard["anchor"]["time_s"] = 2
    hazard["anchor"]["actor_id"] = "another actor"
    assert _summary_html(body).count("class='response-summary-event'") == 2


def test_an_overlapping_threshold_with_a_distinct_later_response_is_not_grouped_away():
    body = report()
    later = next(r for r in body["behavior_analysis"]["events"][1]["responses"] if r["channel"] == "measured_heading_change")
    later.update(status="observed", response_frame=90, response_time_s=4.5, latency_s=2.6, value=6)
    html = _summary_html(body)
    assert html.count("class='response-summary-event'") == 2
    assert "Measured heading change" in html


@pytest.mark.parametrize("changes", [{"status": "unavailable", "window_complete": False}, {"status": "not_observed", "response_frame": None, "value": None}])
def test_missing_or_contradictory_threshold_observations_are_not_grouped_away(changes):
    body = report()
    response = next(r for r in body["behavior_analysis"]["events"][1]["responses"] if r["channel"] == "applied_braking")
    response.update(changes)
    assert _summary_html(body).count("class='response-summary-event'") == 2


def test_incomplete_and_scripted_responses_remain_prominent():
    body = report()
    for response in body["behavior_analysis"]["events"][0]["responses"]:
        response.update(status="unavailable", latency_s=None, response_frame=None, response_time_s=None, value=None, window_complete=False)
    body["behavior_analysis"]["coverage"]["script_intervention_frames"] = 1
    html = _summary_html(body)
    assert "Some response channels or time windows are incomplete" in html
    assert "A complete response could not be established" in html
    assert "Scripted assistance is recorded in 1 frames" in html
    assert "No braking, steering" not in html


def test_same_frame_and_already_active_are_not_reported_as_perception_time():
    event = report()["behavior_analysis"]["events"][0]
    response = event["responses"][1]
    response["latency_s"] = 0
    assert _response_timing(response, event["anchor"]) == "Same recorded input frame"
    response["status"] = "already_active"
    assert _response_timing(response, event["anchor"]) == "Already active; start time unknown"


def test_no_measured_slowdown_after_an_applied_brake_remains_visible():
    body = report()
    for event in body["behavior_analysis"]["events"]:
        slowing = next(r for r in event["responses"] if r["channel"] == "measured_deceleration")
        slowing.update(status="not_observed", latency_s=None, response_frame=None, response_time_s=None, value=None)
    html = _summary_html(body)
    assert "Measured slowdown" in html and "No threshold change" in html
    assert "Full brake command" in html


def test_unknown_actor_names_are_escaped_and_zero_frames_do_not_create_observed_contacts():
    body = report()
    body["behavior_analysis"]["events"][0]["anchor"]["actor_id"] = "<script>actor</script>"
    body["behavior_analysis"]["events"][0]["anchor"]["event_action"] = None
    html = _summary_html(body)
    assert "<script>actor" not in html and "&lt;script&gt;actor" in html
    assert "scenario command" in html
    body["record"]["result"]["metrics"]["coverage"]["collision_frames"] = 0
    assert "Not measured" in outcome_html(body)
    body["record"]["result"]["metrics"]["collision_count"] = 1
    assert ">1 <small>events</small>" in outcome_html(body)
