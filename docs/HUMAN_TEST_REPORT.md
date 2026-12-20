# Poltergeist human testing report

Session opened November 2, 2026. **Acceptance is in progress; release readiness
is not established.** Manual results below come only from the tester's explicit
answers. Automated and source-inspection evidence are recorded separately.

## Current review checkpoint — December 10

The latest application-code checkpoint is `08b90a7`, merged to main after all
five branch and all five main workflow jobs passed. It includes the native
response-window and supplied-route startup fixes. A fresh private portable build
matches all 235 shipped first-party Python modules, passes five native-map route
checks and reproduces 18 response channels from the unchanged saved runs. Its
fresh frozen TransFuser environment passes a separate three-decision synthetic
sensor fixture, with two learned predictions and JSON/CSV/HTML exports. These
are engineering results, not additional manual passes or native driving trials.
The receipts remain under `validation-evidence/explicit-route-package-20261210/`.

- The assisted A/B workspace remains at <http://localhost:5174/#overview>, using
  the same preserved acceptance database and API on port 8001.
- The saved native comparison is available separately at
  <http://localhost:5175/#lab/suite-run/97d512f2-8505-4e9c-a7f0-190c33bc3ff2>,
  using the retained engineering database and API on port 8011. Opening it does
  not launch CARLA or repeat any trial. Providers and automatic CARLA startup
  are disabled in this review service.
- Pulling source does not update an installed Companion. The current private
  portable build is at
  `validation-evidence/explicit-route-package-20261210/portable/Poltergeist-S1-windows-x64`.
  Its model fixture profile is engineering evidence, not the clean first-time
  tester profile. Use a separate prepared acceptance profile for manual checks.
- Trusted signing/feed/update/rollback, remaining personal accessibility and
  workflow observations, a first-time Guided lab tester, independent hardware
  acceptance and live S17–S19 accounts remain open. Checkpoint redistribution
  permission remains unconfirmed; weights have not been published.

The following initial-environment section is historical. Later dated observations
retain their original scope; this checkpoint does not replace them.

## Application and preserved data

- Source: GitHub `main` at `a6f1044dad81028dcc33eaa8d1c5931995bb830c`, checked
  out on `codex/human-acceptance-validation`. The three incoming commits add
  managed-model UI polish, optional OpenAI assistance and GitHub regression checks.
  A subsequent fetch found `894d826` on `main` (dashboard loading/integration
  polish). Its overlap was reviewed; application code remains at `a6f1044`
  during this first experiment. The recorded preflight and manual observations
  do not establish acceptance of that newer frontend. Update and relevant
  rechecks follow the current experiment checkpoint.
- Dashboard: [http://localhost:5174/#overview](http://localhost:5174/#overview).
  API: [http://127.0.0.1:8001](http://127.0.0.1:8001).
- Checkout: `C:\Users\glass\.codex\worktrees\087f\Poltergeist`.
- Dedicated persistent acceptance storage:
  `validation-evidence/human-acceptance-20261102/data`; SQLite is
  `data/database/poltergeist.db` under that session. Both storage and database
  settings were overridden in process environment, with exact dashboard CORS
  origins. Existing `.env` files, normal storage, model assets and recordings
  were preserved. This fresh history intentionally excludes previous experiments.
- Starts use `.venv\Scripts\python.exe -B -m backend` and frontend
  `npm.cmd run dev -- --host 127.0.0.1 --port 5174 --strictPort` in hidden
  background processes. Launch identity, commands and logs are retained in
  `validation-evidence/human-acceptance-20261102/session.json`. Saved process IDs
  are historical identities, not permission to stop a reused PID.
- No browser automation or native window control was used for the initial
  November 2 walkthrough. Later isolated browser engineering checks are
  recorded separately; they neither control the tester's windows nor supply
  personal acceptance verdicts.

## Initial November 2 environment and feature boundaries

| Item | Agent-observed state | Acceptance implication |
| --- | --- | --- |
| OS / CPU / RAM | Windows 11 Home 10.0.26300; Ryzen 7 260, 8 cores / 16 logical processors; 15.31 GiB RAM | This laptop only; no independent-machine acceptance |
| Python | Existing project `.venv`, Python 3.12.15; SQLite 3.53.1 | Core environment available; no venv replacement |
| Node / npm | 24.22.0 / 11.19.1 | Meets frontend engine requirements |
| GPU | RTX 5060 Laptop, 8151 MiB VRAM, NVIDIA 582.05; integrated Radeon 780M also present | Inventory only; no live simulator performance conclusion |
| Core prerequisites | `pip check` and `scripts.doctor --frontend --hardware` exit 0 | Static/dependency preflight only |
| Synthetic | Static readiness says ready to try; separate installation validator passed | User execution/evidence acceptance still required |
| CARLA | Client package 0.9.16 present; launcher exists at `C:\Users\glass\Downloads\poltergiest\CARLA_0.9.16\CarlaUE4.exe`; acceptance backend has no configured/discovered executable | Current dashboard may correctly report missing installation configuration; native client/server match, idle world and live execution remain untested in this session |
| Optional simulation/search packages | NumPy present; OpenCV, Optuna and SciPy absent | Do not advertise the full simulation/optimization extras as installed. Random search is separate from optional Optuna |
| Baseline / starter / sensor pilot | Implemented rule-based controllers | Do not describe these as pretrained perception |
| S16 AIM / S17 Hub at the initial checkpoint | Implemented and previously locally validated, with separate managed CPU environments and pinned assets | That initial source had no trained LiDAR or managed CUDA support. The subsequent [trained TransFuser integration](transfuser-policy.md) adds CPU RGB/LiDAR inference with separate engineering and human checks; gated-account access remains unverified. |
| OpenAI / GitHub | Explicitly disabled for this session | Local deterministic Analyst/Regression/Discovery remain separate; no live provider call or publication claimed |
| Replay | Saved telemetry frames and raw sensor sample inspection | No encoded video player or reconstructed-world playback is implemented |
| Companion / hosted / distribution | Separate application and release surfaces | This local browser session does not accept the installer, account pairing, public hosting, signing or independent hardware |

GPU readings in static tools and the automated synthetic validator are
device-wide point snapshots. They are not attributable CARLA load, peak VRAM,
perception throughput or a driving benchmark.

## Automated supporting evidence

All paths in this table are under the ignored local evidence directory
`validation-evidence/human-acceptance-20261102/`. They contain no manual verdicts.

| Check | Result | Receipt and scope |
| --- | --- | --- |
| Dependency consistency | PASS, exit 0 | `dependency-check.log`, `diagnostics.json` |
| Static doctor | PASS, exit 0 | `doctor.log`; no world changes, inference or package installation |
| Initial API/frontend HTTP probes | PASS, HTTP 200 | `http-preflight.json`, `health.json`, `readiness.json`; not browser acceptance |
| Connection investigation | Health/templates HTTP 200; correct CORS origin and served API URL | `a1-connection-diagnostics.json`; browser's initial failure is retained below |
| Isolated synthetic installation workflow | PASS | `automated-installation/validation.json`; registration, matched executions, sensor fixtures, decisions, analysis, report exports and persistence reopening; separate private data |
| Frontend existing tests | 393 PASS, 0 fail/skip | `frontend-tests.log`; Node tests, not browser or human acceptance |
| Contract consistency | PASS, exit 0 | `frontend-contracts.log`, `frontend-checks.json` |
| Frontend production build/typecheck | PASS, exit 0 | `frontend-build.log`, `frontend-checks.json` |
| Focused backend tests | 516 PASS, 2 skipped, exit 0 | `backend-preflight.log`, `backend-preflight.xml`, `backend-checks.json`; core/API/evidence/agent/model/provider boundary tests; no native GUI or live CARLA acceptance |
| Latest-main integration CI (`af964a1`) | All five jobs PASS: dashboard and Windows/Linux on Python 3.12/3.14 | [Workflow run](https://github.com/bshwao/Poltergeist/actions/runs/41506657613), `github-ci-jobs-af964a1.json`; includes `894d826` in a separate review checkout; automated evidence only, not current human-browser acceptance |

The backend skips are the optional Optuna case (package absent) and a native
symbolic-link case (privilege unavailable). Neither is counted as a pass. The
selected 22 files cover configuration/database/readiness, scenario/simulation
APIs, final integration, registered execution, reports, optimization service,
guided experimentation, Analyst/Regression, AIM camera, Hub/model lifecycle,
sensor runner/manager and optional provider transport boundaries. This is a
focused subset, not a claim that the entire repository test suite ran.

The automated synthetic validator's operation/run IDs and full settings are in
its `validation.json`, `accepted-operation.json` and `comparison.json`; they
are not the tester's first experiment and do not appear in acceptance history.

Disposable U8/U15 inputs are now prepared under this session's `fixtures/`:
`missing-dependency`, `missing-model` and `invalid-suite.json`. Static preflight
confirmed valid dependency-fixture package metadata and absent intentional import,
the missing-model asset rejection, and malformed suite JSON (`fixtures/preflight.json`).
No fixture was registered or launched through the acceptance API. These checks
prepare the negative paths; their human outcomes remain NOT RUN. Installed
dependencies and existing model files were not altered.

## Human observations and current checkpoint

The tester has not supplied a browser name/version or screenshots. No screenshot
or precise user-event timestamp is fabricated. Observations below were reported
in chat on November 2, 2026; assistant diagnostics have their own UTC timestamps.

| Checkpoint | Tester observation | Manual result |
| --- | --- | --- |
| A1 initial open | “Page loads but API is disconnected” | FAIL for the initial connection checkpoint; page rendered |
| A1 retry | After clicking Retry connection: “It now says API connected” | PASS on retest; initial failure retained as H01 |
| A2 readiness | After Refresh setup: “Synthetic is ready to try” | PASS for visible static readiness only |
| Navigation to Scenarios | “Yes, the templates are visible” | PASS for this navigation checkpoint |
| Select Sudden Braking | “Yes, all five fields appear” | PASS for template field visibility only |
| A3–A4 test input entry | “All values are entered and retained” | PASS for the specified form values |
| A5 generation | “Yes, the generated recipe matches” | PASS for the requested map/duration/actors/event preview |
| A6 named-recipe validation | “It says Recipe validated” after the specified rename/validation action | PASS for displayed validation |
| A7 save | “The recipe saved successfully” | PASS for displayed save confirmation |
| A8 synthetic launch | “Run accepted appears” | PASS for visible admission receipt only |
| A9 run detail/status | Tester reports “Completed” after Track this run | PASS for opening the completed run |
| A9 frozen settings | “All recorded settings match” for the requested name, seed, duration, mode and controller | PASS |
| A10 safety metrics and coverage | Tester compared the cards against the saved result and answered “All values and coverage match”: collisions 0, minimum TTC 0.98 s, minimum clearance 1.85 m; observation counts 201/201 and no gaps | PASS for displayed metrics/coverage consistency; synthetic only |
| A11a measured-motion frame inspection — December 5 | After reopening the preserved original run, the tester answered “Yes, the frame and values match” for frame 40 at 2.000 s, speed 12 m/s and throttle/brake/steer all zero | PASS for selecting and inspecting this recorded synthetic frame |
| A11b motion pagination — December 5 | The tester initially reported Next greyed out and supplied a screenshot showing Previous enabled. After clicking Previous, they answered “Yes, Next frames is now enabled.” They then clicked Next and answered “Yes, both match” for Frames 201–201 of 201 and frame 200 / 10.000 s. | PASS for previous/next navigation and the final-page values. Disabled Next on a page including the final frame is expected; no pagination defect was reproduced. The original screenshot is preserved as `validation-evidence/human-acceptance-20261102/user-pagination-1d75d800-20261205.png`. |
| A11c braking decision timeline — December 5 | The tester selected Frame 65 and answered “Yes, all details match” for input 65 → result 66, proposed/applied brake 1.000 and following measured speed 11.600 m/s | PASS for this recorded synthetic braking decision and its following measured result. It does not establish the controller's perception or internal reasoning. |
| A12a event and recorded-response interval — December 5 | In How the vehicle responded, the tester selected the lead event at 2.000 s and answered “Yes, those values match” for anchor frame 40 and Applied braking at 1.250 s after the anchor, linked to response frame 65 | PASS for these displayed recorded-event and control-response values. This is not a perception-time or causal-reasoning measurement. |
| A12b event evidence link — December 5 | After clicking Inspect anchor frame 40, the tester answered “Yes, it selects frame 40 at 2.000 s” | PASS for navigating from the event to its exact recorded telemetry anchor |
| A12c completed stopping episode — December 5 | The tester answered “Yes, all three match” for the single stopping episode's duration 0.100 s, distance 0.050 m and Script influence None recorded | PASS for the displayed recorded synthetic stopping episode. Together with A12a–b, the representative behavior-review checks pass. |
| A13a HTML report — December 5 | After Download HTML report and opening the downloaded file, the tester answered “Yes, it opens and identifies that run” for readable HTML naming HUMAN-A Emergency braking seed101 | PASS for the observed download, readable file and experiment identity |
| A13b JSON report — December 5 | After Download JSON report and opening it in Notepad, the tester answered “Yes, both match” for run ID ae0d8087-8b5f-41d4-a85e-26e4ea0ee26c and collision_count 0 | PASS for this downloaded JSON identity and metric |
| A13c CSV evidence — December 5 | After Download CSV evidence and opening it, the tester answered “Yes, the rows and run ID are present” for nonempty rows and the same original run ID | PASS for this readable CSV export and identity |
| A14a reopen the run after browser refresh — December 5 | The tester refreshed, reopened HUMAN-A Emergency braking seed101 through Simulations and answered “Yes, all three match” for Completed, the original run ID and 201 telemetry frames | PASS for this run persisting through refresh and history navigation |
| A14b reload the saved recipe — December 5 | After Scenarios → Open library → Load, the tester answered “Yes, all values are retained” for the name, seed 101 and duration 10 s | PASS for the inspected saved recipe values |

Confirmed input values: Town10HD_Opt, seed 101, duration 10 s, ego/lead speeds
12 m/s, lead distance 20 m, brake delay 2 s, lead deceleration 6 m/s²,
precipitation/fog 0 and sun altitude 70. Name: `HUMAN-A Emergency braking seed101`.
After the tester's save confirmation, an agent read of the acceptance API found
saved scenario `33199f39-1a7b-42c0-8995-e07d29774b98`, revision 1, with that
name and seed (`human-scenarios.json`). This ID is independently collected
metadata, not an invented user observation. After the launch confirmation, an
agent API read identified run `ae0d8087-8b5f-41d4-a85e-26e4ea0ee26c` with the
same named recipe and expected inputs, `test` mode and `baseline` controller.
The stored record is completed with 201 telemetry frames and 10 simulated
seconds (`human-run-history.json`). These supporting API observations do not
mark the user's run-detail, timeline or report tests as passed. The stored
start/finish timestamps span about 1.95 seconds; this is a synthetic execution
record, not CARLA/GPU performance or the user's perceived UI latency.

The tester confirmed the frozen name, seed 101, duration 10 s, Synthetic test
and baseline controller, then personally confirmed the displayed metrics and
201/201 coverage against the saved record. This is not a real-world safety
conclusion. On December 5, the tester also confirmed selecting recorded frame 40
at 2.000 s with speed 12 m/s and zero controls. The tester subsequently confirmed
returning with Previous and reaching the final
frame with Next, then inspected braking input 65 → result 66 with matching
proposed/applied brake and following measured speed. A11's representative motion,
pagination and decision checks pass. The tester also confirmed the lead-event
anchor and applied-braking interval, then followed its link to frame 40 / 2.000 s.
The tester also confirmed the completed stopping episode's duration, distance and
absence of recorded script influence, opened HTML/JSON/CSV exports, reopened the
saved run after browser refresh and reloaded the saved recipe with its original
name/seed/duration. The assisted A1–A14 first journey passes on this PC. Other
scenarios, unaided first-time Guided lab use, negative paths, performance and
release/integration gates remain separate. Ask for each observed result before
advancing any further manual verdict.

## December 5–8 Test B — pedestrian crossing

Instructed workspace: <http://localhost:5174/#scenarios>, using the preserved
human acceptance profile. The initial history check showed only Test A. A later
user screenshot identified a completed pedestrian run using seed 0, rather than
the planned seed 102. Its recorded defaults and identity are retained separately
below. A corrected seed-102 / 10-second / 8 m/s recipe and completed synthetic
run are now independently identified. Detailed human outcome review remains
open. Earlier acknowledgments do not substitute for its recorded settings.

| Manual action | Tester observation | Result and scope |
| --- | --- | --- |
| B1 select Pedestrian Crossing | “Yes, all four appear” for Pedestrian Speed, Pedestrian Distance, Pedestrian Lateral Offset and Crossing Delay | PASS for template field visibility only |
| B2 enter scenario values | “Yes, all values are retained” for Town10HD_Opt, seed 102, duration 10 s; ego 8, pedestrian 1.4, distance 18, lateral offset 4, crossing delay 1; precipitation/fog 0, sun altitude 70 | PASS for reported form retention only |
| B3 generate the recipe | “Yes, the preview matches” for map/seed/duration, ego speed 8 and pedestrian set_speed at 1 s / 1.4 m/s | PASS for the reported generated preview |
| B4 name and validate | “Yes, Recipe validated appears” after naming HUMAN-B Pedestrian seed102 and Validate JSON | PASS for the reported validation badge |
| B5 save a separate recipe | “Yes, the new recipe saved” after Save new recipe / Save a copy | Earlier confirmation report retained; the initial library check found no stored B recipe. The corrected save is established separately at B12. |
| B6 synthetic baseline launch | “Yes, Run accepted appears” after the specified single launch | Earlier admission-message report retained; it did not establish a matching seed-102 run. |
| B7 track the run | “Completed” after Track this run | The first user history image showed Test A (`ae0d8087-8b5f-41d4-a85e-26e4ea0ee26c`), matching the initial API history. The subsequent B default variant is recorded separately below. |
| B8 identify the default variant — December 6 | The user supplied a history image showing HUMAN-B Pedestrian seed102, run `c29cdab7-dfbf-44b5-a093-80b353685d1e`, Synthetic test, Built-in baseline, completed, and Seed 0 | PASS for those visible identity/status fields. The API independently confirms seed 0, duration 30 s, ego speed 12 m/s and 601 frames. This is retained evidence of an actual default-parameter run, not acceptance of the planned 102 / 10 / 8 case. |
| B9 correct the form — December 6 | “102, 10, 8” after editing Random seed, Experiment duration and Ego Speed | PASS for reported field values; frozen values independently verified at B12–B13 |
| B10 regenerate the corrected recipe | “Yes, the generated recipe shows 102, 10, and 8” | PASS for the reported generated values |
| B11 validate the corrected recipe | “Yes, Recipe validated appears” after the requested rename/validation | PASS for the validation badge only; the requested name ending in “verified” is not established by this answer |
| B12 save the corrected recipe | Screenshot shows HUMAN-B Pedestrian seed102, revision 1, saved ID `8d495fa1-81e3-4b6d-b737-9babff7bf36f` and a success message. Separately the user answered “Saving fails or no confirmation appears” to the question requiring the “verified” suffix. | PASS for the visible save under the original name. API confirms all planned inputs, including seed 102, duration 10 s, ego 8 m/s and pedestrian event at 1 s / 1.4 m/s. The reported save/name problem remains unresolved; do not infer either its cause or a successful rename. Further saves were not requested. |
| B13 launch the corrected recipe | “Yes, a new Run accepted appears”; screenshot identifies `52bedabb-2bcc-4715-bf39-ab8bac1fd87f`, Synthetic test, Built-in baseline and live status completed / 100% | PASS for visible admission and live completion. API independently confirms the exact saved scenario, 201 frames and completed status. Detailed human settings/event/outcome checks remain open. |
| B14 open the corrected run — December 8 | “yes” to the explicit question whether `52bedabb-2bcc-4715-bf39-ab8bac1fd87f` shows Completed and 201 telemetry frames | PASS for the user's observed run-page status/frame count. Recorded-settings, pedestrian event, controls, outcome and export review remain open. |
| B15 inspect the recorded recipe | “yes” after expanding Recorded recipe and execution settings and checking seed 102, duration_s 10 and ego_speed_mps 8 | PASS for those three human-observed frozen recipe values. Event/control/outcome and export review remain open. |
| B16 inspect safety values and observation coverage | “Yes, all values and coverage match” for Collisions 0, Minimum clearance 0.47 m, Minimum TTC “Unavailable / no relevant observation,” all coverage rows 201/201 and no timing gaps | PASS for the user's observed metrics and coverage, including the nonnumeric TTC. Event/control and export review remain open; this is synthetic trace evidence only. |
| B17 inspect the pedestrian event interval | “Yes, those values match” for the pedestrian event at 1.000 s, anchor frame 20, Applied braking 0.900 s after the anchor and response frame 38 | PASS for the event/control interval shown to the tester. The interval describes recorded controls, not known perception time; following measured motion and decision inspection remain open. |
| B18 follow the deceleration citation | “Yes, the frame, time and values match” after Inspect telemetry frame 39 in the Measured deceleration supporting frames; Measured motion selects frame 39 at 1.950 s, speed 7.600 m/s and deceleration 8.000 m/s² | PASS for the exact citation and measured-motion values. The producing decision is inspected separately; this does not establish perception time or real-driving safety. |
| B19 follow the producing decision | “Yes, all decision details match” after Inspect decision frame 38 in the Applied braking supporting frames; input 38 → result 39, proposed/applied brake 1.000 and following measured speed 7.600 m/s | PASS for the linked input, controls and following motion shown to the tester. Exports and saved-result reopening remain open. |
| B20 export and open HTML | “Yes, the report opens and both identifiers match” for the downloaded HTML report, HUMAN-B Pedestrian seed102 and run `52bedabb-2bcc-4715-bf39-ab8bac1fd87f` | PASS for the user-opened readable HTML export and its two identifiers. JSON/CSV exports and saved-result reopening remain open. |
| B21 export and open JSON | “Yes, both match” after downloading/opening the JSON report and finding run `52bedabb-2bcc-4715-bf39-ab8bac1fd87f` with collision_count 0 | PASS for the user-opened JSON export and requested fields. CSV export and saved-result reopening remain open. |

After B21, the user reported that the response information is repetitive and
overwhelming, requested rounded display values, and asked for information
relevant to the scenario. This is new S11 usability work. Existing B14–B21
observations apply to the presentation reviewed before those changes; the
updated summary and evidence navigation require their own human retest.

**Engineering follow-up on December 20, 2026.** In an isolated Edge session
at 390 px, keyboard activation downloaded the corrected pedestrian run's CSV
and JSON and a reload showed the completed run with 201 frames. All 917 CSV
rows matched the corresponding JSON fields after accounting for the separate
generation times and JSON-only telemetry option. All 201 JSON frames matched
the two saved telemetry pages. The exported record matched the preserved
December 6 record. The export panel now explains how to include the frames.
The first reload probe selected a hidden history link. A second check verified
the visible run name and outcome. Manual CSV and reopen checks remain open.

The pictured corrected run is the manual review target:
`52bedabb-2bcc-4715-bf39-ab8bac1fd87f`. The API also contains matching completed
run `494f7eae-3b3e-443b-99f3-2520b2350d5f`, created about 12 seconds earlier.
Both are preserved. The screenshots and answers do not establish whether the
two admissions resulted from separate clicks or another cause; duplicate-click
acceptance is not claimed. No additional launch was requested after identifying
the pictured run. Its API metrics are collisions 0, minimum clearance
0.4724232 m, minimum TTC unavailable, peak deceleration 8 m/s² and one hard
braking episode, with 201/201 covered frames and no gaps. These are independent
record checks. B16–B19 separately establish the user's observed safety fields,
coverage, event interval, exact motion citation and producing decision.

A read-only independent frame audit additionally checks every one of the 201
telemetry frames and 200 decision transitions. Observations match their input
frames, proposed/applied controls match the following telemetry controls, and
no intervention is recorded. Speed changes independently reproduce the 8 m/s²
peak at frame 39 and one hard-braking episode. Direct separation of these
axis-aligned recorded boxes reproduces minimum clearance 0.4724232 m at frame
58. The original run response remains byte-identical. The null TTC is retained
without claiming an independent TTC recomputation. This automated audit is not
a manual verdict or another execution; see the [scoped receipt](validation/human-b-frame-audit-20261208.json).

An isolated engineering browser check reproduced saved-A loading, switching to
Pedestrian Crossing, generating/validating/saving a separate B recipe and one
synthetic launch. Its own QA run `49515428-4d07-4c83-a39c-bac484621230` completed
with 201 frames and the correct B identity; the prior QA recipe was unchanged.
The receipt is `validation-evidence/template-switch-20261205-result.json`.
This QA run does not substitute for the tester's planned HUMAN-B execution.
The initial user history screenshot is preserved as
`validation-evidence/human-acceptance-20261102/user-test-b-history-f83e6652-20261205.png`.
The later seed-0 image and full API record are preserved as
`user-test-b-c29cdab7-a944a5a8-20261206.png` and
`human-b-c29cdab7-20261206.json` in the same directory. Corrected save/admission
screenshots, both matching run records, the behavior analysis and exact saved
recipe are retained with hashes in `human-b-record-receipt-20261206.json` in
that directory. No recipe, run or original evidence was removed.

The isolated rename/validate/Save a copy check also succeeded, preserving its
source recipe exactly (`validation-evidence/renamed-copy-20261206-result.json`).
It created one engineering recipe and no execution. This does not resolve or
override the user's save/name observation. On December 8, the stopped local
services were reopened against their existing databases. The pictured B run's
complete API response remained byte-identical to the December 6 receipt; it
still reports completed with 201 frames. No new human verdict follows from
that service recovery.

## Required manual coverage

Use the [concrete checklist](HUMAN_TEST_CHECKLIST.md), one meaningful action at a
time. Its expected outcomes are test criteria, not observations.

| Requirement / case | Planned evidence | Current human status |
| --- | --- | --- |
| A emergency braking / complete first journey | Saved recipe/revision, run ID, progress, recorded settings, controls/motion, safety coverage, JSON/CSV/HTML exports, reopen | PASS for the assisted synthetic A1–A14 journey on this PC; dated observations above retain each scope |
| B pedestrian crossing | Event timing, proximity, controls and measured outcome | In progress; the user confirms completed status, frozen settings, safety fields/coverage, event interval, exact motion citation and producing decision. Exports and saved-result reopening remain open; the earlier seed-0 variant is preserved. |
| C intersection conflict | Actor interactions, timing, controls and measured outcome | NOT RUN |
| D occluded pedestrian | Synthetic plumbing separately from rendered CARLA visibility/capture evidence | NOT RUN |
| E repeated identical conditions | Three synthetic trials, equal frozen settings/seeds, trace/metric comparison; CARLA variation assessed separately | NOT RUN |
| F two supported configurations | Two fresh trusted starter registrations, eight trials/four matched cells, honest coverage and paired differences | NOT RUN |
| Guided lab / galleries / suites / import / feedback | Explicit save/run/consent, durable suite revision, safe import and export | NOT RUN |
| Discovery / search / reproduction / minimization | Reviewed frozen plan and separate approval, bounded trial accounting, genuine failure evidence or honest no-confirmation result | NOT RUN |
| Analyst / regression review | Exact evidence links, frozen versions, compatible pairs, unavailable coverage | Partial: the native N-A/N-D/N-S and F-N observations below pass in their stated scopes; remaining workflows stay NOT RUN |
| Invalid inputs / missing packages/models | Actionable rejection, preserved draft/identity, no controller fallback | NOT RUN |
| Cancellation / repeat clicks / refresh | Actual active run IDs, terminal state and retained evidence, duplicate-admission observations | NOT RUN |
| Backend loss / restart recovery | Deliberate stop/restart of owned acceptance service only, same database and reopened IDs | Partial: the saved native comparison reopened after an actual API restart (F-N4d); deliberate connection-loss/retry observations remain NOT RUN |
| CARLA execution / connection failure | Verified matching server, idle world, recorded adapter/placement/settings, useful failure without synthetic fallback | NOT RUN |
| S16 / S17 managed-model surfaces | Separate acceptance model profile, lifecycle, inference and real camera inputs/control; optional account gates | NOT RUN |
| Optional OpenAI / GitHub | Configuration-dependent deliberate disclosure/provider/publication observations | NOT RUN / disabled |
| Performance and repeated-run stability | Real user-run wall time, UI observations, per-process CPU/RAM samples; GPU only during relevant actual workload | NOT RUN |

## Prioritized findings

### H01 — Initial dashboard could not connect, recovered on retry

- **Severity:** Medium. The first workflow was blocked until retry; recovery was
  successful. Cause remains open, rather than claiming a fixed product defect.
- **Environment/test:** This Windows laptop, acceptance URL, initial A1.
- **Steps:** Open the acceptance dashboard; inspect the API indicator. The
  tester reported a loaded page with a disconnected API. Click Retry connection.
- **Expected:** Available backend is connected, or a useful recoverable error
  explains why it is unavailable.
- **Actual:** Initial disconnected indicator; connected after one explicit retry.
- **Evidence:** The two direct tester answers above; local subsequent health and
  template requests returned 200 with matching CORS; served Vite module points
  to `http://127.0.0.1:8001` (`a1-connection-diagnostics.json`). No browser console
  error or screenshot was supplied.
- **Suspected cause:** Undetermined. These checks rule out a currently dead
  backend or an obvious configured-origin mismatch; they do not establish the
  original browser request failure.
- **Fix/retest:** No code change justified yet. Human retry PASS. If it recurs,
  capture the visible error, URL/footer and browser/network details before a
  targeted fix. Do not restart healthy services solely from a stale indicator.

### H02 — Dashboard guide omitted implemented navigation/workflows

- **Severity:** Low; source/documentation finding, not a human test failure.
- **Steps/environment:** Compare `docs/dashboard.md` introduction on source
  `a6f1044` with `frontend/src/App.tsx` and current experiment routes.
- **Expected/actual:** Guide should list implemented pages and workflows. It
  listed five pages and said optimization controls were unavailable; source
  implements eight pages and experiment controls.
- **Cause/fix:** Stale documentation. Updated the page list, implemented workflow
  overview and reproduction navigation without changing application behavior.
- **Evidence/retest:** Local documentation diff and source inspection. Human
  navigation acceptance remains limited to the observed pages above.

### H03 — Agent guide retained obsolete Phase 9 restrictions

- **Severity:** Low; source/documentation finding, not a human test failure.
- **Steps/environment:** Read the end of `docs/agent-registry.md` on `a6f1044` and
  compare with implemented agent-aware experiment support.
- **Expected/actual:** Document current support and boundaries. The obsolete
  restriction contradicted implemented comparisons, reproduction/minimization.
- **Cause/fix:** Stale paragraph. Replaced it with implemented support while
  retaining frozen-identity, file/dependency and reproducibility limitations.
- **Evidence/retest:** Local documentation diff/source inspection; manual agent
  workflow and human retest NOT RUN.

### H04 — Live suite appeared stuck and all simulations failed

**Severity High.** On November 6 the tester reported that the dashboard stayed
on “executing” while nothing happened in CARLA. The saved Epic CARLA suite
`8935ef07-4e50-4a30-8b13-42a97cf9207b` requested Town03 with map reload off.
All 12 executions stopped at setup with zero frames because the server had
loaded Town10HD_Opt. The batch finished after about 316 seconds and displayed a
generic completed summary. This obscured the failed simulations.

The suite page now shows submitted, planned and completed simulation counts,
surfaces recorded failures while it runs and links to a failed attempt when a
whole group failed. It labels cached status when a refresh fails. The full
frontend suite passed 402 checks and the production build passed. A separate
browser check loaded the actual failed batch and followed the failure link to
the recorded Town03/Town10HD_Opt error.

The freshly started local CARLA instance again loaded Town10HD_Opt despite the
requested map argument. The additional startup override was also ineffective.
After verifying that the new Epic process owned the endpoint and its world was
empty, the assistant loaded Town03 on that instance. The first standalone
TransFuser retest `4c982385-9326-4ab9-9d1e-1d2c563f9007` recorded 33 frames
and 1.60 simulated seconds before the 120-second cancellation request. The
second retest `8749e36a-81bd-4177-bf42-73c31682c770` completed the same wet dusk
recipe and seed with 121 frames, 6.00 simulated seconds and 8.02 m of ego
displacement. Both restored the world after the run. Native map preparation
was a local recovery step. A fresh server can still start on its default map.
The human retest of the changed failure display and successful live execution
is pending.

The December 4 follow-up also found that the single-run launch page kept only
its original acceptance receipt. It now follows that run's progress and final
status on the same page, displays execution errors, identifies stale status
after a connection failure and offers a refresh action. The implementation
reuses the existing run-status polling and cancellation of reads when hidden.
All 404 frontend tests and the production build passed. The two new regression
cases cover a running-to-failed transition and a failed status refresh. The
December 6 B screenshot confirms the updated single-run panel shows completed /
100% for that synthetic run. The native failed-suite display, failed-read
recovery and live CARLA human retests remain pending.

### H05 — Recipe names can obscure the actual experiment settings

- **Severity:** Medium usability finding; the execution engine did not change
  the recorded recipe. The tester's exact actions leading to the default run
  are not established.
- **Environment/evidence:** The original human B run
  `c29cdab7-dfbf-44b5-a093-80b353685d1e` is named HUMAN-B Pedestrian seed102 but
  records seed 0, duration 30 s and initial ego speed 12 m/s. The subsequent
  corrected run is retained separately. Neither name alone proves its inputs.
- **December 20 follow-up:** In isolated storage, generating the pedestrian
  defaults, changing the form to seed 102, 10 s and 8 m/s, then validating
  the earlier JSON restored seed 0 and 30 s. This reproduces one path to
  the mismatch. The original user's sequence remains unknown.
  Pending edits now offer **Regenerate from form** or **Discard form edits
  and validate JSON**. A 390 px Edge check verified both paths. Keyboard
  regeneration kept 102 / 10 / 8 through validation, copying and reopening,
  with the source recipe unchanged. No simulation ran during the check.
  Manual retest remains open.
- **Engineering reproduction:** Validate a recipe whose name includes seed102
  while its actual seed/duration/ego speed remain 0 / 30 / 12. Before the fix,
  the launch area and acceptance receipt did not expose those three values.
- **Expected:** Users can inspect actual settings beside the launch action and
  compare them with the accepted run, including after editing another recipe.
- **Fix:** Read-only map, random seed, duration and initial ego speed now appear
  above Launch simulation and in the acceptance receipt. The initial speed
  comes from the ego actor, and accepted facts use the returned frozen run
  rather than the current draft. An invalid draft hides its launch summary.
- **Engineering retest:** All 405 frontend tests and the production build pass.
  The new case covers a misleading name, an inconsistent parameter label,
  corrected values, zero initial speed and invalidation. The existing delayed
  acceptance case now verifies that old accepted facts survive newer edits.
  Four widths in each of two themes have no horizontal overflow or automated
  accessibility violations in the changed summary/receipt regions. Receipt
  presentation uses an intercepted saved-record fixture, with no execution.
  See [scoped validation](validation/launch-settings-20261208.json).
- **Human retest:** Pending. These engineering checks do not accept the whole
  S11 display/screen-reader matrix or replace the remaining human B review.

### H06 — Repetitive result information and visual overload

- **Severity:** Medium usability finding, explicitly reported by the tester
  after reviewing B's HTML and JSON. The tester requested fewer repeated
  interpretations, rounded display values, situation-relevant information,
  smoother layouts and a purple color scheme.
- **Expected:** The first view explains the important recorded outcome and
  response without requiring a review of every channel and timing reference.
  Exact evidence, unavailable data and observation limits remain reachable.
- **Change:** Shared light/dark purple tokens; compact history and run metadata;
  relevant outcome cards; a short command/control/motion summary; expandable
  detailed measurements and inspection tools. The two clocks for identical B
  responses are grouped only in the short view. Missing, contradictory or later
  threshold observations are retained. Full channel interpretations, original
  precision and null values remain in the report snapshot, JSON and CSV.
- **Engineering checks:** Saved B remains byte-identical. Full-page light/dark
  checks at four widths find no automated accessibility violations or document
  overflow; exact frame 39 and decision 38 shortcuts open their inspectors and
  return keyboard focus to the finding. Browser checks create no human runs.
  Test B's 201 frames and 200 transitions also pass the separate read-only
  [frame audit](validation/human-b-frame-audit-20261208.json).
- **Human retest — December 9:** S11-P01 PASS: “Yes, the new summary appears”
  after refreshing the saved B run and checking the purple appearance, three
  Run outcome cards, braking at 0.9 s and slowdown at 0.95 s after the command.
  S11-P02 PASS: “Yes, the frame and values match” after **Inspect slowdown**
  opened Measured motion at frame 39 / 1.950 s, speed 7.600 m/s and deceleration
  8.000 m/s². S11-P03 PASS: “Yes, all decision details match” after **Inspect
  braking decision** opened input 38 → result 39, proposed/applied brake 1.000
  and following speed 7.600 m/s. These observations cover those three actions
  only. Revised HTML remains manually NOT RUN; B14–B21 retain their earlier scope.
  Remaining B CSV/reopen and native variant checks are still open. See the
  [presentation receipt](validation/purple-scenario-review-20261208.json).

The tester then requested independent verification instead of further
click-by-click questions, including rechecking earlier uncertain observations.
Subsequent isolated-browser/package checks are engineering evidence; they do
not retroactively create personal PASS results for unobserved human steps.

The December 9 independent browser follow-up passes both new exact-frame links,
the actual HTML/JSON/CSV download controls, B reopening after reload and loading
the exact saved recipe with seed 102 / duration 10 s / ego 8 m/s. Both original
A/B API records, the saved recipe and history remain byte-identical; no new
human-profile run or persistence write was submitted. The original A grey
Next button is reproduced as an end-of-page condition: the frame-40 jump loads
through the final frame. Previous then Next reaches frame 200 / 10.000 s.
These engineering checks are in the
[scoped receipt](validation/acceptance-recheck-20261209.json); they do not turn
the unresolved historical save/name observation into a fixed issue or a human
CSV/reopen PASS.

## Release assessment and remaining work

### November 5–6 human S15 comparison and native evidence checks

**December 20 engineering follow-up.** A read-only check of all twelve
saved trials matched 48 frame-linked Analyst references and 42 replay
highlights to their telemetry times. All twelve braking peaks matched the
velocity and acceleration projections after applying each saved stopped-speed
threshold. In wet dusk seed 103, AIM frame 845477 contributes 19.764 m/s².
Frame 845478 projects to 24.001 m/s² at 0.006 m/s, below the 0.1 m/s
stopped threshold, so its scored deceleration is zero. A 390 px keyboard
check confirmed the inspector explains this and identifies the missing
red-light check on frame 845448. No new simulation was submitted.

Every run lacked the red-light check on its first frame. The six clear
runs recorded zero contact episodes and no severity score. Each wet-dusk
run recorded one contact episode and a score of 100. Both cases had zero
observed severity pairs because comparisons require complete coverage.
The zero change in contact counts therefore cannot establish equal severity.
These checks add no human acceptance verdict.

**Separate startup check on December 20.** On CARLA 0.9.16, Town10HD_Opt,
Low graphics, spawn index 0, the pre-tick ego handle returned the origin
while the accepted spawn was near (−64.64, 24.47) m. The original monitor
found no lane or prior signals. With the accepted pose it found lane −1
on road 296 and 15 signals. The first recorded frame then included the
red-light check. The first short baseline test's output writer failed after
execution. A second 0.1 s check (seed 301, run
`4e997f51-9404-4e05-a6b7-b1ac0cb04c7a`) confirmed all five rule families on
frames 15898–15900. The world returned to asynchronous mode and no test
actors remained. This checks startup coverage for one spawn, without
replaying the comparison or changing any earlier result.

This is a separate engineering-results workspace on source `be11f1d`, served at
`http://localhost:5175` with API `http://127.0.0.1:8011` and preserved storage
`validation-evidence/s10-s19-20261105/data`. It does not replace the earlier
assisted journey or establish first-time Guided lab acceptance.

Suite run: `97d512f2-8505-4e9c-a7f0-190c33bc3ff2`.

| Manual action | Tester observation | Result and scope |
| --- | --- | --- |
| F-N1 open the permanent trained-model suite comparison | “Completed suite and both cases are visible” after opening the supplied link, expecting completed status, Clear lead braking, Wet dusk lead braking and AIM/TransFuser comparison | PASS for opening the completed suite and case visibility only |
| F-N2 select Peak deceleration in Regression Agent | “Peak deceleration stays selected” after the instruction to retain the 1 m/s² threshold and minimum 3 matched pairs | PASS for checkbox selection retention only; report values not yet manually verified |
| F-N3a review the peak-deceleration result | “Yes, those results match” for Clear lead braking, Worsening pattern observed, 3/3 pairs and mean change about +3.667, with threshold 1 m/s² and minimum 3 pairs | PASS for these displayed values only |
| F-N3b review missing severity after refresh | “Yes, severity is unavailable and the review is inconclusive” using the default Heuristic severity / Contact episodes selection | PASS for visible unavailable severity and the default-policy outcome |
| F-N4a download the regression review | “Yes, the JSON file downloaded” after Download regression review, expecting `poltergeist-regression-97d512f2-8505-4e9c-a7f0-190c33bc3ff2.json` | PASS for the observed browser download; the later file-identity check is F-N4c |
| F-N4b reopen the saved comparison | “Yes, the saved comparison is still there” after refreshing, expecting completed status, both named cases and AIM/TransFuser | PASS for persistence across browser refresh; not a backend restart test |
| F-N4c locate and open a fresh regression export — December 5 | The tester could not find the earlier file in browser Downloads. After reopening the same comparison, they answered “yes” to completed status, the download control appearing after review, and a fresh completed download with the expected filename. Asked to open it in Notepad and inspect its identity, they supplied `"operation_id": "97d512f2-8505-4e9c-a7f0-190c33bc3ff2"`. | PASS for the fresh download and readable matching operation identity. The missing earlier download does not establish an export failure. Content follow-ups are F-N4e–g; restart follow-up is F-N4d. |
| F-N4d reopen the comparison after an actual API restart — December 5 | After the assistant restarted only the idle, isolated acceptance API with the same storage, the tester answered “yes” when asked to refresh the saved comparison and confirm completed status, both braking cases and the AIM/TransFuser comparison. | PASS for this saved comparison reopening after restart. The engineering receipt independently preserves the identical two-case, twelve-trial API response. The separate U12 connection-loss/retry observations and other application recovery paths remain NOT RUN. |
| F-N4e inspect the exported result and policy — December 5 | Asked to inspect `state` and `policy` in the downloaded JSON, the tester supplied `state: "inconclusive"`, `minimum_pairs: 3`, and thresholds `severity: 5`, `collision_count: 0`. | PASS for those exported values matching the default review. An independent read of the same saved comparison returns the same state and policy. Assessment follow-up is F-N4f. |
| F-N4f inspect unavailable severity in the export — December 5 | The tester answered “yes” when asked whether the first `metric: "severity"` entry under `assessments` has `observed_pairs: 0` and `mean_change: null`. | PASS for missing severity remaining unavailable in this exported assessment. The independent saved-report read agrees. The observed contact follow-up is F-N4g. |
| F-N4g inspect an observed contact comparison in the export — December 5 | The tester answered “Yes, both match” when asked whether the first `metric: "collision_count"` assessment has `observed_pairs: 3` and `mean_change: 0`. | PASS for the observed pair denominator and numeric zero in this exported assessment. Together with F-N4f, the inspected export distinguishes an observed zero difference from an unavailable value. The independent saved-report read agrees. |
| N-A1 open the saved native candidate | “Yes, all three match” for completed status, CARLA mode and 121 telemetry frames on `1033955b-efe0-4003-9682-2a01296909dc` | PASS for visible run identity/status/mode/frame count |
| N-A2 analyze the saved candidate | “Yes, the coverage, value and frame match” for 121 reviewed frames, incomplete safety coverage and about 26.4 m/s² at frame 815261 / 1.200 s | PASS for the displayed Analyst summary and braking citation |
| N-A3 follow the peak-frame link | “Yes, it selects that frame and value” after Inspect frame 815261, expecting Measured motion at 1.200 s and about 26.351 m/s² | PASS for the selected frame/time and displayed deceleration |
| N-D1 inspect the first recorded decision | “Yes, those details match” for input 815237 → result 815238, `carla_sensors`, withheld actor inputs and no script interventions | PASS for the displayed input, outcome and control context |
| N-S1 inspect the recorded front camera input | “Yes, the image and verification appear” after Inspect recorded input for frame 815237 | PASS for the image and byte length / SHA-256 verification badge |
| N-S2 inspect the recorded LiDAR input | “Yes, the point count and verification match” for 15,255 XYZI points and the verification badge on the same decision | PASS for the count and verification display |

Native execution, independent metric/report audits and CI are engineering
evidence recorded separately. Only the explicit observations above establish
these manual passes. The December 5 follow-up verifies the downloaded operation
identity, exported state/policy, unavailable severity, observed contact comparison
and this comparison reopening after the API restart. These representative
report/export/reopen follow-ups pass on this PC. The original synthetic Test A
also now passes A1–A14. Broader connection-loss/recovery behavior remains
unobserved. See the
[restart receipt](validation/s15-restart-20261205.json).

### November 5 engineering findings under the adjusted S10–S19 plan

These are engineering reproductions and checks, not new personal PASS results.
The [S10–S19 record](validation/s10-s19-acceptance-20261105.md) retains exact
plans, failed attempts, source/trace fingerprints and regression receipts.

- **E04 — High: native localhost connection failure.** The owned Epic CARLA
  server answered at `127.0.0.1` but timed out at `localhost`, causing an admitted
  discovery attempt to fail with zero frames. The isolated acceptance runtime
  now uses the working address, with a passing native readiness check and an
  actual completed 201-frame CARLA run. Ordinary environment files were retained.
  Human retest: NOT RUN.
- **E05 — High: observed braking rejected because overall severity is missing.**
  Run `593baf0c-23b6-4a57-87eb-dbe32472360e` has four hard-braking episodes and
  201/201 braking observations, while an unchecked initial traffic-rule frame
  makes severity null. Discovery previously discarded the positive named evidence.
  `failure-policy-v2` now permits an explicit kind with no severity filter to use
  its own observations, preserves null scores through saved reports/UI and
  still requires valid severity for a positive severity threshold. The original
  journal is unchanged. Automated regression and the approved six-run Epic
  batch pass: two candidates, two matching confirmations each, within budget.
  Human retest: NOT RUN.
- **E06 — Medium: peak-deceleration link opened the review-window start.**
  The native peak occurs at frame 59275 / 0.20 s; the original Analyst linked
  frame 59271 / 0 s. Braking/behavior evidence now retains the actual witness,
  including both frames for a velocity-derived interval. Regression cases and
  the same saved native trace verify the corrected link; source and telemetry
  fingerprints are unchanged. The original baseline-run human retest remains
  NOT RUN. The separate trained-run N-A3 observation now confirms the same
  actual-peak navigation behavior on frame 815261 / 1.200 s.
- **E07 — Medium: registered-agent integration test stopped waiting before the
  permitted worker startup deadline.** The reported
  [main workflow](https://github.com/bshwao/Poltergeist/actions/runs/47583057580)
  failed only on Windows/Python 3.12: the timeline restart test exhausted its
  15-second wait while the simulation was still running (3,676 tests passed).
  Worker startup itself allows 30 seconds, followed by reset, execution and
  finalization. The shared integration wait now allows 60 seconds; application
  operation deadlines and all result/evidence assertions are unchanged. The
  [later main run](https://github.com/bshwao/Poltergeist/actions/runs/47584887208)
  passed all five jobs before this fix, supporting an intermittent timing issue.
  Focused process/timeline/registered-agent validation passed all 100 tests in
  314.12 seconds, including the real worker deadline and cancellation checks
  (`validation-evidence/ci-timing-20261205.xml`). The fix at `b21ad73` then passed
  [all five GitHub jobs](https://github.com/bshwao/Poltergeist/actions/runs/47604247505),
  including Windows/Python 3.12; see the
  [validation receipt](validation/windows-worker-wait-20261205.json). This is an
  engineering CI finding, not a new manual application PASS or FAIL.

**Not accepted for release.** The assisted synthetic Test A and scoped native
comparison/report/evidence checks have explicit human observations. The remaining
scenario cases, unaided Guided lab use, negative/recovery paths, performance and
all implemented feature gates have not been comprehensively accepted. Six
realistic cases are prepared; unobserved outcomes remain NOT RUN. Broader hardware,
independent users, installed visual acceptance, real provider accounts and public
distribution have separate gates.

### December 5 S16 native pedestrian engineering checks

Two separately journaled six-second Low-graphics Town10HD_Opt checks completed
using the existing frozen AIM and TransFuser registrations. Each retained 121
native telemetry frames and 120 decisions, with native RGB/LiDAR inputs and
withheld other-actor ground truth at the policy boundary. AIM explicitly ignores
the extra declared LiDAR. The ego moved 2.875 m / 3.032 m respectively; the walker
moved 6.560 m in each run. Both duration windows expired before arrival.

The initial custom pedestrian position was correctly rejected during setup
(`214dbd45-3a9a-4cf7-b26c-7b52287c45f1`, zero frames). Its world state and failure
remain retained. A read-only map preflight selected and validated a configured
crossing and framework route, then a frozen replacement admitted at most two
additional executions: three aggregate attempts including that failure. Prior
S13/S15 plans and results were not readmitted. A preliminary recipe-freezing
validation error is also retained and admitted no execution.

The saved-input audit verified all 484 samples (175,992,496 bytes), 3,739,531
finite LiDAR points and 480 decision-input references. All original bytes remain
unchanged. TransFuser's 61 fresh predictions, 58 held predictions and one warmup
retain their exact originating sensor hashes/frames. The
[native receipt](validation/s16-pedestrian-20261205.json) records timings,
coverage, identities, journals and the failed attempt. This verifies engineering
input/control coverage; it does not add a manual PASS, new native server control
readback, hazard-avoidance result, route completion or broad driving-quality claim.

For a confirmed reproducible product issue, retain exact inputs/IDs and actual
error, apply the smallest relevant fix, run its meaningful regression checks,
then request the tester's affected action again. Only the tester's report can
close its manual retest.

### December 9 native scene and response-window engineering checks

These are independent engineering observations. Human Tests C/D and their
manual retests remain NOT RUN; no new personal PASS is inferred.

- **E08 — Medium: supplied route points are ambiguous at overlapping roads.**
  The new AIM intersection attempt `681c3674-6128-486a-9e39-9d45d19dc4bf`
  failed during initialization with “Driving task destination is not reachable
  through the bounded forward road network.” One initial telemetry frame and
  two sensor samples were retained; simulated execution duration was zero.
  The retained native initial packet first fails because the car has rolled
  about 0.2 m beyond the first supplied point. Separate read-only map inspection
  reproduces later projection onto an overlapping road. Actor-placement
  preflight had omitted the full route resolver. The original sensor-policy
  follow-up used destination-only routing; that historical workaround is retained.
  The December 10 engineering fix validates the complete corridor and traversed
  prefix, starts guidance at measured progress, and retains alternative connected
  native lanes until subsequent supplied positions disambiguate them. Original
  inputs, valid lane offsets/elevation and destination are preserved. Five real
  packaged-map checks, 168 focused checks and a separate one-second live baseline
  regression pass. The latter retains all 37 supplied points in the recipe and
  all future points in resolved guidance; it records 21 frames, 20 decisions and
  clean world restoration. This fixes the reproduced initialization issue in
  engineering scope. Human retest: NOT RUN; trained-policy inference is not
  requalified by that baseline check. See the
  [routing receipt](validation/explicit-route-fix-20261210.json).
- **E09 — Medium: complete native response windows appeared truncated.**
  All 18 response channels across the three saved follow-up runs reported an
  incomplete window despite continuous telemetry and complete decision coverage.
  CARLA's accumulated timestep placed the nominal end a few tens of nanoseconds
  beyond a `1e-9` boundary check. Analysis now tolerates single-precision clock
  roundoff, capped well below both the sample interval and review window. All
  18 channels now correctly report complete observation windows, with unchanged
  response witnesses, latencies, source records and stored safety metrics.
  Six new regression cases cover both rounding directions, missing endpoints,
  maximum-length windows and distinct submicrosecond samples; 89 focused
  analysis/API/report checks pass. Retest used the same saved traces and started
  no simulation. The browser confirms removal of the false response warnings
  while preserving the real partial-safety-coverage warning. Human retest:
  NOT RUN. See the [fix receipt](validation/native-response-window-fix-20261209.json).

The retained four-attempt accounting comprises the setup failure plus two
occluded-pedestrian runs (AIM and TransFuser) and one TransFuser intersection
run. The three completed ten-second windows contain 603 telemetry frames,
600 decisions and 1,206 native RGB/LiDAR samples. Every sample and all 1,200
decision-input references pass the saved-input audit. All three route tasks
time out after small ego displacement. Peak deceleration occurs before the
configured hazard command, during changing initial height/vertical velocity;
its cause is not established and it is not described as a hazard response.
These records establish input/control coverage, not successful navigation,
avoidance or broad safety. Original operations, registrations, assets and the
human B record remain preserved. The owned Low/offscreen server was stopped
after clean world restoration. See the
[native scene receipt](validation/s16-cross-scenes-20261209.json).
