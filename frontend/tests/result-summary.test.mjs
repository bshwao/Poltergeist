import assert from "node:assert/strict";
import { after, test } from "node:test";
import { readFile } from "node:fs/promises";
import { loadComponents } from "../scripts/load-components.mjs";

const loaded = await loadComponents("components/result-summary.ts");
const { displayNumber, outcomeFacts, partialSafetyEvidence, summaryEvents, summaryResponses, responseTiming, eventTitle } = loaded.module;
after(() => loaded.cleanup());
const fixture = JSON.parse(await readFile(new URL("fixtures/behavior-review.json", import.meta.url), "utf8"));
const pedestrian = JSON.parse(await readFile(new URL("fixtures/pedestrian-summary.json", import.meta.url), "utf8"));
const clone = () => structuredClone(fixture.analysis);

test("display rounding removes padding without turning missing or tiny positive measurements into zero", () => {
  for (const [input, expected] of [[null, "Not measured"], [0, "0"], [0.9, "0.9"], [.95, "0.95"], [.05, "0.05"], [.4724232, "0.47"], [8.000000000000036, "8"], [.0004, "<0.01"]]) {
    assert.equal(displayNumber(input), expected);
  }
});

test("command summaries group only overlapping same-actor timing references and never discard later or other-actor events", () => {
  const a = clone(), sample = a.events[0]; a.settings.response_window_s = 3;
  const event = (id, kind, actor, time) => ({ ...structuredClone(sample), anchor: { ...sample.anchor, id, kind, actor_id: actor, time_s: time } });
  a.events = [event("command", "scenario_event", "pedestrian", 1), event("same", "measured_hazard", "pedestrian", 1.9),
    event("other", "measured_hazard", "vehicle", 2), event("later", "measured_hazard", "pedestrian", 8)];
  const before = JSON.stringify(a);
  assert.deepEqual(summaryEvents(a).map(e => e.anchor.id), ["command", "other", "later"]);
  assert.equal(JSON.stringify(a), before);
  a.events = a.events.slice(1); assert.equal(summaryEvents(a).length, 3);
});

test("identical proposals are secondary but differing applied-control evidence remains relevant", () => {
  const event = clone().events[0];
  const applied = event.responses.find(r => r.channel === "applied_braking");
  Object.assign(applied, { status: "observed", latency_s: .9, value: 1 });
  const proposed = event.responses.find(r => r.channel === "proposed_braking");
  Object.assign(proposed, { ...applied, channel: "proposed_braking" });
  assert.ok(!summaryResponses(event).some(r => r.channel === "proposed_braking"));
  proposed.value = .4;
  assert.ok(summaryResponses(event).some(r => r.channel === "proposed_braking"));
  applied.status = "unavailable";
  assert.ok(summaryResponses(event).some(r => r.channel === "proposed_braking"));
});

test("a later response in an overlapping threshold window is never hidden by clock grouping", () => {
  const a = structuredClone(pedestrian.analysis);
  const later = a.events[1].responses.find(r => r.channel === "measured_heading_change");
  Object.assign(later, { status: "observed", response_frame: 90, response_time_s: 4.5, latency_s: 2.6, value: 6 });
  assert.equal(summaryEvents(a).length, 2);
  assert.ok(summaryResponses(a.events[1]).some(r => r.channel === "measured_heading_change"));
});

test("an overlapping threshold with missing or contradictory observations remains visible", () => {
  for (const changes of [{ status: "unavailable", window_complete: false }, { status: "not_observed", response_frame: null, value: null }]) {
    const a = structuredClone(pedestrian.analysis);
    Object.assign(a.events[1].responses.find(r => r.channel === "applied_braking"), changes);
    assert.equal(summaryEvents(a).length, 2);
  }
});

test("same frame, already active, absent response and unavailable evidence have distinct summaries", () => {
  const event = clone().events[0], r = event.responses[0];
  Object.assign(r, { channel: "applied_braking", status: "observed", latency_s: 0 });
  assert.equal(responseTiming(r, event), "Same recorded input frame");
  r.status = "already_active"; assert.match(responseTiming(r, event), /start time unknown/);
  r.status = "not_observed"; r.window_complete = false; assert.match(responseTiming(r, event), /recorded portion/);
  r.status = "unavailable"; assert.match(responseTiming(r, event), /Not measurable/);
});

test("an absent measured response remains relevant after an applied control", () => {
  const event = structuredClone(pedestrian.analysis.events[0]);
  const slowing = event.responses.find(r => r.channel === "measured_deceleration");
  Object.assign(slowing, { status: "not_observed", latency_s: null, response_frame: null, response_time_s: null, value: null });
  assert.ok(summaryResponses(event).includes(slowing));
  assert.match(responseTiming(slowing, event), /No threshold change/);
  const applied = event.responses.find(r => r.channel === "applied_braking");
  Object.assign(applied, { status: "unavailable", latency_s: null, response_frame: null, response_time_s: null, value: null });
  assert.ok(summaryResponses(event).includes(applied), "An observed proposal must not hide missing applied-control evidence");
});

test("pedestrian outcome emphasizes observed contact, proximity and braking without empty TTC or route cards", () => {
  const metrics = clone().stored_safety_metrics;
  Object.assign(metrics, { collision_count: 0, min_clearance_m: .4724, min_ttc_s: null, max_deceleration_mps2: 8,
    traffic_violation_count: 0, max_stopping_distance_m: null });
  const result = { metrics, simulation: { status: "completed", scenario: { template: "pedestrian_crossing", actors: [{ type: "ego_vehicle" }, { type: "pedestrian" }] } } };
  assert.deepEqual(outcomeFacts(result).map(f => f.label), ["Collisions recorded", "Closest recorded gap", "Peak deceleration"]);
  assert.equal(outcomeFacts(result)[0].value, 0);
  metrics.coverage.collision_frames = 0;
  assert.equal(outcomeFacts(result)[0].value, null); assert.equal(partialSafetyEvidence(result), true);
  metrics.collision_count = 1; assert.equal(outcomeFacts(result)[0].value, 1, "Positive recorded outcomes remain visible when frame coverage is missing");
  metrics.traffic_violation_count = 1;
  assert.ok(outcomeFacts(result).some(f => f.label === "Traffic violations"));
});

test("scenario labels describe commands without claiming a pedestrian actually moved or was perceived", () => {
  const event = clone().events[0];
  Object.assign(event.anchor, { kind: "scenario_event", event_action: "set_speed", actor_id: "pedestrian", ego_event: false, event_index: 0 });
  assert.equal(eventTitle(event, { actors: [{ id: "pedestrian", type: "pedestrian" }], events: [{ action: "set_speed", speed_mps: 1.4 }] }), "Pedestrian speed command");
  event.anchor.event_action = null;
  assert.equal(eventTitle(event), "pedestrian scenario command");
  Object.assign(event.anchor, { kind: "measured_hazard", ttc_s: null, clearance_m: 1.9 });
  assert.equal(eventTitle(event), "Recorded gap threshold");
});
