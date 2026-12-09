import type { BehaviorAnalysis, BehaviorResponse, Scenario } from "../types/generated";
import type { InspectEvidence } from "./BehaviorReview";
import { displayNumber, eventTitle, responseTiming, summaryEvents, summaryResponses } from "./result-summary";

const labels: Record<BehaviorResponse["channel"], string> = {
  applied_braking: "Applied braking", measured_deceleration: "Measured slowdown",
  applied_steering_change: "Applied steering change", measured_heading_change: "Measured heading change",
  proposed_braking: "Proposed braking", proposed_steering_change: "Proposed steering change",
};
const inspectLabels: Record<BehaviorResponse["channel"], string> = {
  applied_braking: "Inspect braking decision", measured_deceleration: "Inspect slowdown",
  applied_steering_change: "Inspect steering decision", measured_heading_change: "Inspect heading change",
  proposed_braking: "Inspect proposed braking", proposed_steering_change: "Inspect proposed steering",
};

export function BehaviorSummary({ analysis: a, scenario, inspect, openDetails }: {
  analysis: BehaviorAnalysis; scenario?: Scenario; inspect: InspectEvidence; openDetails: (eventId?: string) => void;
}) {
  const events = summaryEvents(a);
  const incomplete = a.execution_status !== "completed" || a.coverage.telemetry_gaps > 0 || a.coverage.decision_coverage !== "complete"
    || a.events.some(event => event.responses.some(r => !r.window_complete || r.status === "unavailable"));
  return <div className="behavior-summary" aria-label="Scenario response summary">
    <p className="field-hint">{a.mode === "test" ? "Synthetic trace" : "CARLA recording"} · Recorded timing; perception time is unknown.</p>
    {incomplete && <p className="notice warning-notice">Some evidence is incomplete. The summary covers the available observations.</p>}
    {a.coverage.script_intervention_frames > 0 && <p className="notice warning-notice">Scripted assistance is recorded in {a.coverage.script_intervention_frames} frames. Applied controls may include those interventions.</p>}
    {a.coverage.response_events_truncated && <p className="notice warning-notice">The event list was capped. Some event anchors are outside this review.</p>}
    {a.driving_outcome && <p className="task-summary"><strong>Route task:</strong> {a.driving_outcome.status.replace(/_/g, " ")} · {a.driving_outcome.termination_reason.replace(/_/g, " ")}</p>}
    {events.slice(0, 3).map(event => {
      const responses = summaryResponses(event);
      const partial = event.responses.some(r => !r.window_complete || r.status === "unavailable");
      return <article className="response-summary-event" key={event.anchor.id}>
        <div className="response-summary-heading"><h3>{eventTitle(event, scenario)}</h3><span>{displayNumber(event.anchor.time_s)} s</span></div>
        {event.anchor.ego_event && <p className="field-hint">Scripted ego action</p>}
        {event.anchor.kind === "measured_hazard" && <p className="field-hint">Evaluator measurement · {event.anchor.actor_id}. This does not establish that the agent perceived it.</p>}
        {partial && <p className="response-summary-warning">Some response channels or time windows are incomplete.</p>}
        {responses.length ? <ul className="response-summary-list">{responses.map(r => {
          const measured = r.channel.startsWith("measured_");
          const hasDecision = r.evidence.some(span => span.source === "decisions");
          const canInspect = r.response_frame !== null && (measured || hasDecision);
          return <li key={r.channel}>
            <div><span>{labels[r.channel]}</span><strong>{responseTiming(r, event)}</strong>
              {r.attribution === "script_influenced" && <small>Includes scripted assistance</small>}
              {r.channel.endsWith("braking") && r.value !== null && <small>{r.value === 1 ? "Full" : `${displayNumber(r.value * 100)}%`} brake {r.channel.startsWith("proposed_") ? "proposal" : "command"}</small>}
              {!r.window_complete && <small>Partial observation window</small>}
              {r.channel.startsWith("proposed_") && <small>Proposal differs from the recorded applied-control evidence</small>}
            </div>
            <button type="button" className="button secondary small" onClick={() => canInspect
              ? inspect(measured ? "telemetry" : "decisions", r.response_frame!) : openDetails(event.anchor.id)}>
              {canInspect ? inspectLabels[r.channel] : "View supporting evidence"}
            </button>
          </li>;
        })}</ul> : <p>{partial ? "A complete response could not be established from the available evidence."
          : "No braking, steering or measured-motion change reached the review thresholds in this window."}</p>}
      </article>;
    })}
    {events.length === 0 && <p>No event response can be summarized from this recording.</p>}
    {events.length > 3 && <button type="button" className="button secondary small" onClick={() => openDetails()}>Review all {events.length} event summaries</button>}
    <details className="summary-explanation"><summary>How to read these timings</summary>
      <p>Each interval starts at its labelled command or measured threshold. “Same recorded input frame” means the two timestamps align; it is not a perception-time measurement. An already-active signal has no known start time.</p>
      <p>Values are rounded for display. Full channel results, observation windows and exact frames are available below.</p>
    </details>
  </div>;
}
