"""Portable views of measured facts, agent statements and qualified descriptions."""

from html import escape
import json
import math


DIAGNOSTIC_RECORD_LIMIT = 200
DIAGNOSTIC_BYTE_LIMIT = 1024 * 1024
CHANNEL_LABELS = {
    "proposed_braking": "Proposed braking", "applied_braking": "Applied braking",
    "proposed_steering_change": "Proposed steering change", "applied_steering_change": "Applied steering change",
    "measured_deceleration": "Measured deceleration", "measured_heading_change": "Measured heading change",
}
ATTRIBUTION_LABELS = {
    "sdk_agent": "Autonomous agent", "baseline_controller": "Baseline controller",
    "legacy_custom": "Custom controller (legacy)", "script_influenced": "Script influenced",
    "unknown": "Unknown", "measured_motion": "Measured vehicle motion",
}


class DiagnosticEvidence:
    """Retain an explicitly bounded prefix, never the agent's observations."""

    def __init__(self):
        self.records = []
        self.total_decisions = self.unresolved_inputs = self.with_diagnostics = self.json_bytes = 0
        self.full = False

    def __call__(self, record):
        self.total_decisions += 1
        self.unresolved_inputs += record.status == "unresolved"
        diagnostics = None if record.agent_result is None else record.agent_result.diagnostics
        if diagnostics is None:
            return
        self.with_diagnostics += 1
        if self.full:
            return
        item = {"frame": record.frame, "time_s": record.time_s, "control_mode": record.control_mode,
                "interventions": list(record.interventions), "diagnostics": diagnostics.model_dump(mode="json")}
        size = len(json.dumps(item, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode("utf-8"))
        if len(self.records) >= DIAGNOSTIC_RECORD_LIMIT or self.json_bytes + size > DIAGNOSTIC_BYTE_LIMIT:
            self.full = True
            return
        self.records.append(item)
        self.json_bytes += size

    def export(self, available):
        return {
            "source": "recorded_agent_diagnostics", "timeline_available": available,
            "total_decisions": self.total_decisions, "unresolved_inputs": self.unresolved_inputs,
            "decisions_with_diagnostics": self.with_diagnostics, "retained_records": len(self.records),
            "max_records": DIAGNOSTIC_RECORD_LIMIT, "max_record_json_bytes": DIAGNOSTIC_BYTE_LIMIT,
            "retained_record_json_bytes": self.json_bytes, "truncated": self.with_diagnostics > len(self.records),
            "records": self.records,
            "notes": [
                "These are agent-supplied statements, not verified internal reasoning or causal explanations.",
                "The earliest diagnostic-bearing records are retained until either cap is reached; later records remain in the original decision timeline.",
                "The byte cap counts compact UTF-8 JSON record objects before report formatting; formatting and the surrounding report add bytes.",
                "Absent diagnostics or unresolved inputs do not imply that the agent had no internal state. No observation or sensor payload is copied by this collector.",
            ],
        }


def qualified_interpretations(analysis):
    """Describe the same measured channels without attributing perception/intent."""
    descriptions = []
    for event in analysis["events"]:
        anchor = event["anchor"]
        for response in event["responses"]:
            channel = CHANNEL_LABELS[response["channel"]]
            status = response["status"]
            if status == "observed":
                statement = f"{channel}: threshold onset observed {response['latency_s']:.3f} s after the defined anchor."
            elif status == "already_active":
                statement = f"{channel}: already active at the anchor or first observation; onset latency is unknown."
            elif status == "not_observed":
                statement = f"{channel}: no response observed within the measured window."
            else:
                statement = f"{channel}: unavailable; the saved evidence does not establish a response interval."
            statement += " Observation window: " + ("complete." if response["window_complete"] else "incomplete.")
            if response["attribution"] == "script_influenced":
                statement += " Includes scenario assistance; do not credit an independent agent response."
            statement += " This does not establish when a hazard was perceived or why a control was chosen."
            descriptions.append({"event_id": anchor["id"], "anchor_source": anchor["source"],
                "channel": response["channel"], "status": status, "attribution": response["attribution"],
                "statement": statement, "evidence": response["evidence"]})
    return descriptions


def _text(value):
    return escape("Unknown" if value is None else str(value))


def _json(value):
    return escape(json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2))


def _table(headers, rows, caption):
    heading = "".join(f"<th scope='col'>{_text(item)}</th>" for item in headers)
    body = "".join("<tr>" + "".join((f'<th scope="row">{cell}</th>' if index == 0 else f"<td>{cell}</td>")
                    for index, cell in enumerate(row)) + "</tr>" for row in rows)
    return f"<div class='table-scroll' tabindex='0' role='region' aria-label='{_text(caption)}'><table><caption>{_text(caption)}</caption><thead><tr>{heading}</tr></thead><tbody>{body}</tbody></table></div>"


def _evidence(spans):
    if not spans:
        return "No supporting frames available"
    return "<br>".join(f"{_text(span['source'])}: frames {span['first_frame']}–{span['last_frame']}, "
                         f"{span['first_time_s']:.3f}–{span['last_time_s']:.3f} s" for span in spans)


def _measure(value):
    if value["value"] is None:
        return "Unavailable"
    return f"{value['value'] * 100:.1f}%" if value["unit"] == "fraction" else f"{value['value']:.3f} {_text(value['unit'])}"


def display_number(value):
    """Round presentation only; preserve zero, missing values and tiny magnitudes."""
    if value is None or not math.isfinite(value):
        return "Not measured"
    if value != 0 and abs(value) < .01:
        return "<0.01" if value > 0 else ">−0.01"
    return f"{value:,.2f}".rstrip("0").rstrip(".")


def outcome_html(report):
    result = report["record"]["result"]
    metrics = result["metrics"]
    scenario = report["record"]["simulation"]["scenario"]
    facts = [("Collisions recorded", metrics["collision_count"] if metrics["coverage"]["collision_frames"] > 0 or (metrics["collision_count"] or 0) > 0 else None, "events")]
    if metrics["min_clearance_m"] is not None or len(scenario["actors"]) > 1:
        facts.append(("Closest recorded gap", metrics["min_clearance_m"], "m"))
    if scenario.get("template") in {"sudden_braking", "pedestrian_crossing", "occluded_pedestrian", "intersection"} or (metrics["max_deceleration_mps2"] or 0) > .5 or (metrics["collision_count"] or 0) > 0:
        facts.append(("Peak deceleration", metrics["max_deceleration_mps2"], "m/s²"))
    if metrics["min_ttc_s"] is not None:
        facts.append(("Minimum recorded TTC", metrics["min_ttc_s"], "s"))
    if (metrics["traffic_violation_count"] or 0) > 0 or scenario.get("template") == "intersection" or scenario.get("driving_task"):
        facts.append(("Traffic violations", metrics["traffic_violation_count"], "events"))
    if metrics["max_stopping_distance_m"] is not None:
        facts.append(("Completed stopping distance", metrics["max_stopping_distance_m"], "m"))
    cards = []
    for label, value, unit in facts:
        unit_html = f" <small>{_text(unit)}</small>" if value is not None else ""
        cards.append(f"<div><dt>{_text(label)}</dt><dd>{_text(display_number(value))}{unit_html}</dd></div>")
    return "<dl class='outcome-summary'>" + "".join(cards) + "</dl>"


def _event_title(event, scenario):
    anchor = event["anchor"]
    if anchor["kind"] == "measured_hazard":
        return "Recorded TTC threshold" if anchor["ttc_s"] is not None else "Recorded gap threshold" if anchor["clearance_m"] is not None else "Recorded interaction threshold"
    actor = next((actor for actor in scenario["actors"] if actor["id"] == anchor["actor_id"]), None)
    subject = "Ego vehicle" if anchor["ego_event"] else "Pedestrian" if actor and actor["type"] == "pedestrian" else "Vehicle" if actor and actor["type"] == "vehicle" else anchor["actor_id"]
    if anchor["event_action"] == "brake":
        return subject + " braking command"
    if anchor["event_action"] != "set_speed":
        return subject + " scenario command"
    index = anchor["event_index"]
    command = scenario["events"][index] if index is not None and index < len(scenario["events"]) else None
    if actor and actor["type"] == "pedestrian" and actor["id"] == "pedestrian" and scenario.get("template") in {"pedestrian_crossing", "occluded_pedestrian"} and command and command["action"] == "set_speed" and command["speed_mps"] > 0:
        return "Pedestrian crossing command"
    return subject + (" stop command" if command and command["action"] == "set_speed" and command["speed_mps"] == 0 else " speed command")


def _response_timing(response, anchor):
    status = response["status"]
    if status == "already_active":
        return "Already active; start time unknown"
    if status == "unavailable":
        return "Not measurable from the saved evidence"
    if status == "not_observed":
        return "No threshold change in the full review window" if response["window_complete"] else "No threshold change in the recorded portion"
    if response["latency_s"] == 0:
        return "Same recorded frame" if response["channel"].startswith("measured_") else "Same recorded input frame"
    reference = "command" if anchor["kind"] == "scenario_event" else "threshold"
    return f"{display_number(response['latency_s'])} s after {reference}"


def _same_recorded_responses(command, event):
    return all(any(other["channel"] == response["channel"] and all(other[key] == response[key] for key in ("status", "response_frame", "value", "attribution", "window_complete"))
        for other in command["responses"]) for response in event["responses"])


def _summary_html(report):
    analysis = report["behavior_analysis"]
    scenario = report["record"]["simulation"]["scenario"]
    scripted = [event for event in analysis["events"] if event["anchor"]["kind"] == "scenario_event"]
    events = [event for event in analysis["events"] if event["anchor"]["kind"] == "scenario_event" or not any(
        command["anchor"]["actor_id"] == event["anchor"]["actor_id"] and command["anchor"]["time_s"] <= event["anchor"]["time_s"] <= command["anchor"]["time_s"] + analysis["settings"]["response_window_s"] and _same_recorded_responses(command, event) for command in scripted)]
    labels = {"applied_braking": "Applied braking", "measured_deceleration": "Measured slowdown", "applied_steering_change": "Applied steering change", "measured_heading_change": "Measured heading change", "proposed_braking": "Proposed braking", "proposed_steering_change": "Proposed steering change"}
    snapshot = analysis["agent_snapshot"]
    controller = f"{snapshot['manifest']['name']} · v{snapshot['manifest']['version']}" if snapshot else "Built-in baseline" if analysis["agent"] == "baseline" else "Controller identity not recorded"
    parts = [f"<section id='response-summary'><h2>How the vehicle responded</h2><p>{_text(controller)} · {'Synthetic trace' if analysis['mode'] == 'test' else 'CARLA recording'}</p><p>Timing compares recorded commands, controls and motion. These intervals do not measure perception.</p>"]
    if analysis["execution_status"] != "completed" or analysis["coverage"]["telemetry_gaps"] or analysis["coverage"]["decision_coverage"] != "complete" or any(not r["window_complete"] or r["status"] == "unavailable" for event in analysis["events"] for r in event["responses"]):
        parts.append("<p class='warning'>Some evidence is incomplete. The summary covers the available observations.</p>")
    if analysis["coverage"]["script_intervention_frames"]:
        parts.append(f"<p class='warning'>Scripted assistance is recorded in {analysis['coverage']['script_intervention_frames']} frames.</p>")
    if analysis["coverage"]["response_events_truncated"]:
        parts.append("<p class='warning'>The event list was capped. Some event anchors are outside this review.</p>")
    if analysis["driving_outcome"]:
        outcome = analysis["driving_outcome"]
        parts.append(f"<p><strong>Route task:</strong> {_text(outcome['status'].replace('_', ' '))} · {_text(outcome['termination_reason'].replace('_', ' '))}</p>")
    for event in events[:3]:
        anchor = event["anchor"]
        parts.append(f"<article class='response-summary-event'><h3>{_text(_event_title(event, scenario))}</h3><p>At {_text(display_number(anchor['time_s']))} s</p>")
        if anchor["ego_event"]:
            parts.append("<p>Scripted ego action</p>")
        if anchor["kind"] == "measured_hazard":
            parts.append(f"<p>Evaluator measurement · {_text(anchor['actor_id'])}. This does not establish that the agent perceived it.</p>")
        partial = any(not r["window_complete"] or r["status"] == "unavailable" for r in event["responses"])
        if partial:
            parts.append("<p class='warning'>Some response channels or time windows are incomplete.</p>")
        responses = []
        for response in event["responses"]:
            active = response["status"] in {"observed", "already_active"}
            if response["channel"].startswith("proposed_"):
                applied = next((r for r in event["responses"] if r["channel"] == response["channel"].replace("proposed_", "applied_")), None)
                if not applied or not (active or applied["status"] in {"observed", "already_active"}) or all(response[key] == applied[key] for key in ("status", "value", "latency_s", "attribution")):
                    continue
            elif not active:
                related = "applied_braking" if response["channel"] == "measured_deceleration" else "applied_steering_change" if response["channel"] == "measured_heading_change" else response["channel"].replace("applied_", "proposed_")
                if not any(r["channel"] == related and r["status"] in {"observed", "already_active"} for r in event["responses"]):
                    continue
            responses.append(response)
        if not responses:
            parts.append("<p>" + ("A complete response could not be established from the available evidence." if partial else "No braking, steering or measured-motion change reached the review thresholds in this window.") + "</p>")
        else:
            parts.append("<dl class='response-summary-list'>")
            for response in responses:
                timing = _response_timing(response, anchor)
                parts.append(f"<div><dt>{_text(labels[response['channel']])}</dt><dd>{_text(timing)}")
                if response["attribution"] == "script_influenced":
                    parts.append("<small> · Includes scripted assistance</small>")
                if response["channel"].endswith("braking") and response["value"] is not None:
                    amount = "Full" if response["value"] == 1 else display_number(response["value"] * 100) + "%"
                    kind = "proposal" if response["channel"].startswith("proposed_") else "command"
                    parts.append(f"<small> · {_text(amount)} brake {kind}</small>")
                if not response["window_complete"]:
                    parts.append("<small> · Partial observation window</small>")
                parts.append("</dd></div>")
            parts.append("</dl>")
        parts.append("</article>")
    if not events:
        parts.append("<p>No event response can be summarized from this recording.</p>")
    parts.append("<p>Summary values are rounded. Other timing references, channel results and exact frames are in the full details below.</p></section>")
    return "".join(parts)


def behavior_html(report):
    """All retained findings are readable offline, keyboard accessible and escaped."""
    a = report["behavior_analysis"]
    diagnostics = report["agent_reported_diagnostics"]
    snapshot = a["agent_snapshot"]
    name = (f"{snapshot['manifest']['name']} · v{snapshot['manifest']['version']} · registration {snapshot['registration_id']}"
            if snapshot else "Built-in baseline" if a["agent"] == "baseline" else "Custom agent; version not recorded")
    source = "Not recorded" if a["agent_inputs"] is None else a["agent_inputs"]["source"]
    measures = [("Maximum deceleration", a["braking"]["max_deceleration"]), ("Hard-braking episodes", a["braking"]["hard_braking_count"]),
        ("Maximum route deviation", a["route"]["max_deviation"]), ("Mean route deviation", a["route"]["mean_deviation"]),
        ("Recorded route progress", a["route"]["recorded_progress"]), ("Recorded route length", a["route"]["recorded_length"]),
        ("Recorded route completion", a["route"]["recorded_completion_fraction"])]
    rows = [[_text(label), _measure(m), _text(f"{m['coverage']}: {m['observed_samples']} / {m['eligible_samples']} eligible samples"),
             _text(m["reason"] or "—"), _evidence(m["evidence"])] for label, m in measures]
    parts = [_summary_html(report), "<details id='behavior-details'><summary>All measured behavior and exact frames</summary>", f"<section id='behavior'><h2>Measured behavior</h2><p>{_text(name)}<br>Input source: {_text(source)} · control authority: {_text(a['control_mode'] or 'Not recorded')} · analysis version {_text(a['schema_version'])}</p>",
        "<p>Task completion, execution status and safety are separate outcomes. Evaluator ground truth does not establish what an agent perceived. Unknown values are never replaced by zero.</p>",
        _table(["Measurement", "Value", "Coverage", "Limit", "Supporting frames"], rows, "Measured braking and route behavior")]
    outcome = a["driving_outcome"]
    parts.append(f"<h3>Recorded driving task</h3><p>{_text('Not recorded' if outcome is None else outcome['status'] + ' · ' + outcome['termination_reason'])}</p><p>{_evidence(a['task_evidence'])}</p>")
    parts.append(f"<h3>Coverage and effective settings</h3><p>Braking settings source: {_text(a['braking']['settings_source'])}. Original safety metrics and their settings are unchanged.</p><pre>{_json(a['coverage'])}</pre><h4>Analysis thresholds and caps</h4><pre>{_json(a['settings'])}</pre><h4>Recorded braking evaluation settings</h4><pre>{_json(a['braking']['settings'])}</pre>")
    parts.append(f"<h3>Events and measured responses</h3><p>{len(a['events'])} of {a['coverage']['total_response_events']} anchors retained. Output truncated: {_text(a['coverage']['response_events_truncated'])}. Zero anchors do not establish a hazard-free run.</p>")
    if not a["events"]:
        parts.append("<p>No response anchors are available.</p>")
    for index, event in enumerate(a["events"]):
        anchor = event["anchor"]
        rows = []
        for response in event["responses"]:
            status = (f"{response['latency_s']:.3f} s after anchor" if response["status"] == "observed" else
                "Already active; onset unknown" if response["status"] == "already_active" else
                "No response observed in measured window" if response["status"] == "not_observed" else "Unavailable")
            interval = f"{status}<br>{'Complete' if response['window_complete'] else 'Incomplete'} observation window; observed through {_text(response['observed_until_s'])} s / ends {response['window_end_s']:.3f} s"
            if response["reason"]:
                interval += "<br>" + _text(response["reason"])
            detail = f"Threshold: {response['threshold']:.3f} {_text(response['unit'])}<br>Value: {_text(response['value'])} · response frame {_text(response['response_frame'])} at {_text(response['response_time_s'])} s<br>Reference frame {_text(response['reference_frame'])}; value {_text(response['reference_value'])}"
            attribution = ATTRIBUTION_LABELS[response["attribution"]]
            if response["attribution"] == "script_influenced":
                attribution += "; includes scenario assistance, not an independent agent response"
            rows.append([_text(CHANNEL_LABELS[response["channel"]]), interval, _text(attribution), detail, _evidence(response["evidence"])])
        parts.append(f"<section class='event' id='behavior-event-{index}'><h4>Event {index + 1}: {_text(anchor['kind'])} · {_text(anchor['actor_id'])}</h4><p>Source: {_text(anchor['source'])} · onset: {_text(anchor['onset'])} · anchor {anchor['time_s']:.3f} s · frame {_text(anchor['frame'])}<br>Scheduled command: {_text(anchor['scheduled_time_s'])} s · action {_text(anchor['event_action'])} · ego script: {_text(anchor['ego_event'])}<br>Evaluator TTC: {_text(anchor['ttc_s'])} s · clearance: {_text(anchor['clearance_m'])} m · limit: {_text(anchor['reason'] or '—')}</p>")
        parts.append(_table(["Signal", "Observed interval", "Attribution", "Threshold and reference", "Supporting frames"], rows, f"Responses to event {index + 1}") + "</section>")
    stops = a["braking"]["stopping_episodes"]
    parts.append(f"<h3>Completed stopping episodes</h3><p>{len(stops)} of {a['braking']['total_stopping_episodes']} episodes retained. Output truncated: {_text(a['braking']['episodes_truncated'])}. Distance is integrated from measured speed.</p>")
    parts.append(_table(["Stop", "Duration", "Distance", "Script influence", "Supporting frames"], [[str(i + 1), f"{s['duration_s']:.3f} s", f"{s['distance_m']:.3f} m",
        _text(f"{'Unknown' if s['script_influenced'] is None else 'Yes' if s['script_influenced'] else 'None recorded'} · {s['intervention_frames']} intervention frames"), _evidence([s["evidence"]])] for i, s in enumerate(stops)], "Completed stops") if stops else "<p>No completed stops were measurable.</p>")
    parts.append("<h3>Evidence limits</h3><ul>" + "".join(f"<li>{_text(note)}</li>" for note in a["interpretation_notes"]) + "</ul></section>")
    parts.append(f"<section id='agent-statements'><h2>Agent-reported diagnostics</h2><p>Agent-supplied statements, not verified internal reasoning or causality. Timeline available: {_text(diagnostics['timeline_available'])}. {diagnostics['retained_records']} of {diagnostics['decisions_with_diagnostics']} diagnostic-bearing decisions retained; truncated: {_text(diagnostics['truncated'])}. {diagnostics['unresolved_inputs']} unresolved inputs.</p><ul>" + "".join(f"<li>{_text(note)}</li>" for note in diagnostics["notes"]) + "</ul>")
    if not diagnostics["records"]:
        parts.append("<p>No agent diagnostics were retained or reported. Missing statements are not reconstructed.</p>")
    for record in diagnostics["records"]:
        parts.append(f"<h3 id='agent-diagnostics-f{record['frame']}'>Input frame {record['frame']} · {record['time_s']:.3f} s</h3><pre>{_json(record)}</pre>")
    parts.append("</section><section id='qualified-interpretations'><h2>Qualified interpretations</h2><p>Descriptions of recorded measurements; no internal reasoning, perception time or causality is inferred.</p><ol>")
    parts.extend(f"<li><strong>{_text(item['event_id'])}</strong> · {_text(item['anchor_source'])} · {_text(ATTRIBUTION_LABELS[item['attribution']])}: {_text(item['statement'])}<p>{_evidence(item['evidence'])}</p></li>" for item in report["qualified_interpretations"])
    parts.append("</ol></section></details>")
    return "".join(parts)
