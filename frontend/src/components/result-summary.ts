import type { BehaviorAnalysis, BehaviorResponse, Scenario, SimulationResult } from "../types/generated";

export type RecordedEvent = BehaviorAnalysis["events"][number];

/** Display precision only. Never use these strings in evaluation or exports. */
export function displayNumber(value: number | null | undefined): string {
  if (typeof value !== "number" || !Number.isFinite(value)) return "Not measured";
  if (value !== 0 && Math.abs(value) < .01) return value > 0 ? "<0.01" : ">−0.01";
  return new Intl.NumberFormat("en", { maximumFractionDigits: 2 }).format(value);
}

export function outcomeFacts(result: SimulationResult) {
  const { metrics: m, simulation: { scenario } } = result;
  const facts = [{ label: "Collisions recorded", value: m.coverage.collision_frames > 0 || (m.collision_count ?? 0) > 0 ? m.collision_count : null, unit: "events" }];
  if (m.min_clearance_m !== null || scenario.actors.length > 1) facts.push({ label: "Closest recorded gap", value: m.min_clearance_m, unit: "m" });
  const brakingScenario = ["sudden_braking", "pedestrian_crossing", "occluded_pedestrian", "intersection"].includes(scenario.template ?? "");
  if (brakingScenario || (m.max_deceleration_mps2 ?? 0) > .5 || (m.collision_count ?? 0) > 0) {
    facts.push({ label: "Peak deceleration", value: m.max_deceleration_mps2, unit: "m/s²" });
  }
  if (m.min_ttc_s !== null) facts.push({ label: "Minimum recorded TTC", value: m.min_ttc_s, unit: "s" });
  if ((m.traffic_violation_count ?? 0) > 0 || scenario.template === "intersection" || scenario.driving_task) {
    facts.push({ label: "Traffic violations", value: m.traffic_violation_count, unit: "events" });
  }
  if (m.max_stopping_distance_m !== null) facts.push({ label: "Completed stopping distance", value: m.max_stopping_distance_m, unit: "m" });
  return facts;
}

export function partialSafetyEvidence(result: SimulationResult): boolean {
  const c = result.metrics.coverage;
  return result.simulation.status !== "completed" || c.has_gaps || c.total_frames === 0
    || [c.collision_frames, c.braking_frames, c.clearance_frames, c.ttc_frames, c.traffic_rule_frames].some(n => n < c.total_frames)
    || c.clearance_pairs < c.actor_pairs || c.ttc_pairs < c.actor_pairs;
}

export function summaryEvents(analysis: BehaviorAnalysis): RecordedEvent[] {
  const scripted = analysis.events.filter(event => event.anchor.kind === "scenario_event");
  // Group alternate clocks only when they add no distinct recorded response.
  // A threshold's longer window may contain a later change worth showing.
  return analysis.events.filter(event => event.anchor.kind === "scenario_event" || !scripted.some(command =>
    command.anchor.actor_id === event.anchor.actor_id && event.anchor.time_s >= command.anchor.time_s
    && event.anchor.time_s <= command.anchor.time_s + analysis.settings.response_window_s
    && event.responses.every(response => command.responses.some(other =>
      other.channel === response.channel && other.status === response.status && other.response_frame === response.response_frame
      && other.value === response.value && other.attribution === response.attribution && other.window_complete === response.window_complete))));
}

export function eventTitle(event: RecordedEvent, scenario?: Scenario): string {
  const a = event.anchor;
  if (a.kind === "measured_hazard") return a.ttc_s !== null ? "Recorded TTC threshold" : a.clearance_m !== null ? "Recorded gap threshold" : "Recorded interaction threshold";
  const actor = scenario?.actors.find(actor => actor.id === a.actor_id);
  const subject = a.ego_event ? "Ego vehicle" : actor?.type === "pedestrian" ? "Pedestrian" : actor?.type === "vehicle" ? "Vehicle" : a.actor_id;
  if (a.event_action === "brake") return `${subject} braking command`;
  if (a.event_action !== "set_speed") return `${subject} scenario command`;
  const command = a.event_index === null ? null : scenario?.events[a.event_index];
  if (actor?.type === "pedestrian" && actor.id === "pedestrian" && ["pedestrian_crossing", "occluded_pedestrian"].includes(scenario?.template ?? "")
    && command?.action === "set_speed" && command.speed_mps > 0) return "Pedestrian crossing command";
  if (command?.action === "set_speed") return `${subject} ${command.speed_mps === 0 ? "stop" : "speed"} command`;
  return `${subject} speed command`;
}

const active = (r: BehaviorResponse) => r.status === "observed" || r.status === "already_active";
export function summaryResponses(event: RecordedEvent): BehaviorResponse[] {
  return event.responses.filter(r => {
    if (!r.channel.startsWith("proposed_")) {
      const related = r.channel === "measured_deceleration" ? "applied_braking"
        : r.channel === "measured_heading_change" ? "applied_steering_change" : r.channel.replace("applied_", "proposed_");
      return active(r) || event.responses.some(other => other.channel === related && active(other));
    }
    const applied = event.responses.find(other => other.channel === r.channel.replace("proposed_", "applied_"));
    return applied !== undefined && (active(r) || active(applied))
      && (r.status !== applied.status || r.value !== applied.value || r.latency_s !== applied.latency_s || r.attribution !== applied.attribution);
  });
}

export function responseTiming(r: BehaviorResponse, event: RecordedEvent): string {
  if (r.status === "already_active") return "Already active; start time unknown";
  if (r.status === "unavailable") return "Not measurable from the saved evidence";
  if (r.status === "not_observed") return r.window_complete ? "No threshold change in the full review window" : "No threshold change in the recorded portion";
  if (r.latency_s === 0) return r.channel.startsWith("measured_") ? "Same recorded frame" : "Same recorded input frame";
  return `${displayNumber(r.latency_s)} s after ${event.anchor.kind === "scenario_event" ? "command" : "threshold"}`;
}
