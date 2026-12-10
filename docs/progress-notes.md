# S0–S19 progress notes

Updated November 5, 2026. The latest checks cover the
[S13 live Epic discovery and S14 frame-reference fixes](validation/s10-s19-acceptance-20261105.md),
[S8 public recording review](validation/s8-public-wan-20261104.md),
[S10 HTTPS update route](evidence-capacity-release.md#s10-signing-and-safe-update-tooling),
[S11 visual usability](visual-usability.md#november-4-checks-on-this-pc) and
[S12 first-time tester preparation](guided-experimentation.md#acceptance-record).
Earlier work covers
[S6 local reliability](validation/s6-local-reliability-20261103.md) and
[public S5 deployment](validation/s5-vps-deployment-20261103.md). The earlier
[S1–S3 local completion](validation/s1-s3-local-completion-20261102.md)
used this PC.
This adds a map-aware first CARLA run, current reproducible delivery artifacts
and a correction to recovery ownership during uninstall. The current acceptance
pass uses this PC, including the first-time tester session. The previous
[repository polish receipt](validation/repository-polish-20261102.md)
records the broader regression review.
**S19 optional local GitHub regression checks are implemented**,
with live App/CI acceptance open. **S18 optional local OpenAI assistance is implemented**,
with live provider-account acceptance open. **S16 managed camera policy and S17 Hugging Face integration are locally validated**,
alongside the open acceptance
gates for S3, S6 and S11. Previous checkpoint: **S8 live recording review locally
validated; S9 private capacity target met; S10 native update tooling validated
with signing/external acceptance deferred**.
Abrupt power-loss acceptance remains open for S6. S11–S19 have been assigned
roadmap numbers.
The previous checkpoint branch was `codex/s16-s17-sensor-policy-huggingface`, based on GitHub `main`
at `f146686`. The S14/S15 coverage checkpoint passed all five CI jobs and was
fast-forwarded into GitHub and the original local main checkout. The November 3
capacity runs closed the local 100-device S9 latency gate. Earlier branch
and CI references describe their recorded checkpoints.
The S11 foundation is merged; its five-job branch validation passed.
The earlier `codex/s7-managed-ai` branch is preserved separately.
All earlier branch histories were fast-forwarded into GitHub and local `main`
at `2d9e784`; its branch and main five-job CI matrices pass.

This branch includes the earlier S0 collision presets, S1 private runtime and
S2 desktop companion and S3 installer/setup flow. The latest changes add the
account/pairing foundation and desktop consent controls for S4, plus the separate
hosted dashboard for S5.
The full [roadmap](scalability-plan.md) also tracks broader release qualification.

| Step | Current state | Evidence or remaining work |
| --- | --- | --- |
| S0 — Collision stress scenarios | Implemented and locally validated | Twelve presets; 36 calibration and 60 held-out CARLA trials with the unchanged baseline. See [measurements and limits](collision-stress.md). |
| S1 — Standalone packaging | Implemented and validated on this PC | Current offline builds are byte-identical; relocated private-runtime, synthetic/CARLA/SDK checks pass on this PC. Redistribution review and a native support matrix remain open. |
| S2 — Companion application | Private implementation locally validated | Interactive synthetic and live CARLA runs, exports and history after reopening. Native callbacks also cover diagnostics and imports. See [desktop guide](companion.md). |
| S3 — Installer and onboarding | Private prototype validated on this PC | Per-user installer, CARLA discovery/setup, visual onboarding, compatibility/hardware checks, opt-in shortcuts/startup, repair and data-preserving uninstall. |
| **S4 — Hosted backend and pairing** | **Private completion criterion verified on this PC** | Owner control, cross-account denial and revocation pass with real loopback TLS/WSS. The current installed Companion proof also verifies Windows DPAPI, explicit consent and durable results. See [current validation](validation/s4-s5-local-20261102.md). |
| **S5 — Website integration** | **Public acceptance passed on this PC** | The public dashboard paired the packaged Companion, completed a real CARLA baseline, and recovered its result after browser reload. See [VPS deployment and acceptance](validation/s5-vps-deployment-20261103.md). |
| **S6 — Reliable remote execution** | **Local fault, Windows sleep and Wi-Fi outage checks passed** | The coordinator fences queued sends against revoked or expired connections. Browser TCP interruption preserves device isolation and reconciles cancellation. Real coordinator and CARLA process loss, native CARLA cancellation/finalization, and the installed Companion suspension workflow have local evidence. The packaged Companion recovered the original result from the production VPS after Windows sleep and a physical Wi-Fi outage. Abrupt power-loss acceptance remains open. See [reliability evidence](remote-reliability.md). |
| **S7 — Managed AI installations** | **CPU implementation validated on this PC** | Separate pinned interpreter/dependencies, verified weights, actual import/inference checks, explicit local registration, starter choice, repair/removal and execution use leases. See [managed AI installations](managed-ai.md) and [environment validation](validation/s7-environment.md). |
| S8 — Evidence delivery | Loopback and single-client public acceptance passed at the 120-second hosted limit | The public browser reviewed 4,802 camera and LiDAR samples in 193 pages using 3.61 MB of responses from a 606 MB capture. Preview integrity and reload passed. The local ZIP, quota and explicit removal checks also passed. See [public validation](validation/s8-public-wan-20261104.md) and [loopback validation](validation/s8-120-local-20261103.md). |
| S9 — Multi-user capacity | Simulated 25- and 100-device HTTPS targets passed; concurrent local CARLA exceeded the latency target | The adjusted Caddy pool passed twice at 100 devices, with p95 of 1.703 s and 1.781 s. The later same-PC CARLA overlap completed all 500 commands and 100 cross-owner denials at 2.656 s p95. Production load and provider costs remain open. See the [upstream pool comparison](evidence-capacity-release.md#caddy-upstream-connection-reuse) and [CARLA overlap](evidence-capacity-release.md#concurrent-local-carla-recording). |
| S10 — Distribution and release | HTTPS delivery and signing preflight validated locally | The update route passed verified loopback TLS. Windows verified the local Microsoft SignTool, and release preflight rejected a missing certificate before creating build files. Signed install, update, rollback and public feed activation require a publisher identity. See [release acceptance](evidence-capacity-release.md#s10-signing-and-safe-update-tooling). |
| **S11 — Visual design and usability** | **In progress. Experimental accessibility install and repair passed** | Browser layout and native Windows visual checks passed. All 35 native callback cases passed. Two Tk 9.1 validation archives matched byte for byte. A separate MSAA client completed a synthetic first run in the installed Companion. Repair preserved the database byte for byte, and the repaired Companion reopened the same run. Windows contrast themes, screen-reader interaction and first-time user acceptance remain open. See [S11 plan](visual-usability.md). |
| S12 — Guided experimentation and adoption | Application delivered; first-time tester session prepared | Guided first experiment, sixteen illustrated scenes, saved suites, per-case matched comparisons, exact-frame highlights and deliberate feedback in both dashboards. A clean test workspace is ready on this PC. Consented tester observations and verified follow-up changes remain. See [workflow guide](guided-experimentation.md). |
| S13 — Failure Discovery Agent | Same-PC live Epic discovery passed | Six approved CARLA executions confirmed two seeded hard-braking candidates with two repetitions each: 60 reserved simulated seconds and 72.43 wall-clock seconds within a 600-second limit. All 1,206 frames and selected Analyst references were audited; actors, settings and weather restored. Unknown overall severity stays null. The two earlier unknown attempts remain recorded. See the [live receipt](validation/s13-live-epic-20261105.json). |
| S14 — Evidence Analyst Agent | Broader native frame and missing-evidence checks passed | Six native runs retain partial rule coverage and exact selected frame/time links. All 24 missing/corrupt/truncated/dropped-frame probes on private copies return unavailable without invented observations; originals remain unchanged. See the [audit receipt](validation/s14-native-missing-20261105.json). Independent human review and broader representative evidence remain. |
| S15 — Regression Agent | Frozen trained-model comparison audited; representative human report/export/restart follow-ups passed on this PC | Twelve Epic Town03 executions compare AIM camera with TransFuser on the same declared rig, two weather cases and three matched seeds. All 1,452 frames, 1,440 controls, six pairs and twelve assessments were audited. The tester confirmed the clear-case peak result, unavailable severity, download identity, exported default policy/null severity, three observed contact pairs with zero mean change and saved comparison after an actual API restart. Broader acceptance remains open. See the [native receipt](validation/s15-trained-models-20261105.json), [restart receipt](validation/s15-restart-20261205.json) and [human report](HUMAN_TEST_REPORT.md). |
| S16 — Sensor-based driving agents | Managed camera/fusion validation expanded to a native pedestrian scene | Retains upstream parity, 80 native control reads and the twelve-run trained-model comparison. Two new six-second Low Town10 pedestrian checks add 242 frames / 240 decisions; all 484 RGB/LiDAR samples and their prediction origins were audited. Both vehicles moved, both windows expired before arrival and the same world was restored after each run. The initial zero-frame placement failure remains retained. Human/hardware acceptance and checkpoint distribution rights remain open. See the [pedestrian receipt](validation/s16-pedestrian-20261205.json) and [fusion policy](transfuser-policy.md). |
| S17 — Hugging Face integration | Private implementation; real public-source lifecycle locally validated | Curated immutable PlanT pin, bounded metadata confirmation, protected explicit account controls, resumable/hash-verified assets and owned repair/removal. Real anonymous transfer/reopen/removal and native dummy-token protection pass. Actual gated-account and independent-machine acceptance remain. See [managed AI](managed-ai.md). |
| S18 — OpenAI integration | Private local implementation delivered | Exact selected/redacted disclosure, one-call approval, durable usage reservations, checked discovery drafts and verified observation selection. Live account acceptance remains open; the account/device relay exposes no external-disclosure actions. See [OpenAI assistance](openai-assistance.md). |
| S19 — GitHub integration | Private local implementation delivered | Frozen package/model pins verified against both full commits, exact selected-disclosure approval, policy-specific CI conclusions, durable publication reservations and read-only reconciliation. Live App/branch-protection acceptance remains open. See [GitHub checks](github-reporting.md). |

## Latest work

- S16 adds the official pretrained AIM image-to-waypoint baseline independently
  of PlanT. The app persists the selected model, prepares its pinned CPU pack,
  verifies actual learned inference and registers both readiness and weight
  identities. Native sensor frames, hashes, predicted waypoints, timing and
  proposed/applied controls remain in the ordinary decision evidence.
  Rendered validation exposed a shared CARLA control-delivery problem: 3 of 229
  ordinary asynchronous submissions reported the previous input in an isolated
  diagnostic. All 229 acknowledged submissions matched. Ego commands now wait
  for acknowledgement before the single world tick; missing/rejected responses
  fail without advancing the world. The final focused suite passes 187 tests
  with two native symlink capability skips. The preceding full source suite
  passed 3,487 tests with 39 optional/platform skips, excluding native GUI cases.
  The final packaged run passes 80 real RGB decisions and native control reads
  on CARLA 0.9.16 / Town10HD_Opt, Low graphics, with the separate Torch 2.6 CPU
  pack. Ego displacement is 1.3087 m from rest; policy p95 is 0.09235 s and maximum
  0.11139 s against the unchanged one-second budget. Actors/settings/weather
  restore, the controller closes, and the separate owned server helper stops.
  All 6,317 bundle files remain unchanged. See the
  [validation record](validation/s16-s17-sensor-hub-20261101.json), including
  retained startup/assembly/observer failures. This does not establish 20 Hz
  wall-time driving, road safety or independent-machine acceptance.
- S17 adds a curated Hub provider without changing existing PlanT cache ownership.
  Source metadata must match the built-in revision, filename, size, LFS digest
  and license. Optional account credentials use a separate current-user DPAPI
  record and never follow redirects. A real public transfer paused at 265,818
  bytes, reopened, received the exact remaining range with HTTP 206 and verified
  all 446,559,352 bytes before owned removal. The final isolated portable build
  repeated that lifecycle; its 6,317 integrity files remained unchanged and all
  215 shipped application Python modules matched source. The source check alone never grants inference
  readiness. No personal token or gated-model access was used.
- S14/S15 live CARLA validation exposed two coverage issues. S14 now distinguishes
  empty event lists from fully checked rule channels. S15 validates each selected
  measurement independently, retaining full observation requirements for its
  channels and keeping severity dependent on complete safety coverage. The
  reference brake-only and candidate throttle-only SDK packages ran on three
  fixed-spawn CARLA seeds; all three contact differences are +1 episode, while
  severity remains inconclusive because initial rule coverage is incomplete.
  The checks use an isolated private runtime/profile and cold saved-evidence
  reviews. Independent human, learned-model and broader hardware acceptance
  remain open. See [live evidence and limits](evidence-regression-agents.md) and
  the [validation receipt](validation/s14-s15-live-coverage-20261031.json).

- S9 now reuses path names while checking fresh filesystem metadata on every
  transaction, keeps command readback on the relay loop, and combines adjacent
  delivery checks without caching authorization. Full policy/grant checks still
  occur before pending work is marked and before each send. Explicit `sniffio`
  avoids repeated missing-module searches in HTTPcore; the core and portable
  dependency lists now match the declared HTTP client requirements. At 100
  devices the final p95 is 4.31 s, still above two seconds, with all 500 commands
  and 100 denials correct. At 25 devices p95 0.641 s passes with no retries.
  See [all measurements and limits](evidence-capacity-release.md) and the
  [scoped checkpoint](validation/s9-relay-overhead-20261031.json). This does not
  close the 100-device or external hardware/provider gates.

- S14/S15 review saved evidence without running a controller or creating new
  experiments. The two report engines pass 24 focused tests, with five new relay
  cases and 19 guided-workflow checks in the final 48-test run. A broader backend
  run passes 355 tests. All 381 frontend unit tests, 27 local browser journeys,
  contract checks and both builds pass. Connected-browser feature acceptance
  also passes. All five GitHub jobs passed at `11bd256`, which was fast-forwarded
  into GitHub and the original local main checkout. Its private portable CLI
  checks match 207 device-source modules and verify 6,293 files before and after
  the synthetic SDK/review workflow. See the
  [scoped review-agent record](validation/s14-s15-review-agents-20261031.json).
  Relay checks cover old-companion negotiation, owner/generation isolation and
  revoked evidence permission. Reviews verify recorded scores against saved
  traces and share a bounded read budget, including actual read sizes on growing
  files. A regression review requires a fresh explicit action when switching
  suite results. Missing evidence remains unknown. Current tests use synthetic
  evidence; no learned-model, live CARLA or independent human-review claim is made.

- The connected-browser CI follow-up exposed a second issue: leaving an evidence
  view can leave its transfer slot occupied briefly, so an immediate suite save
  received `transfer_busy`. Guided RPCs now honor that explicit pre-admission
  refusal with a bounded wait and the same frozen request bytes/identity; they
  never automatically replay network failures or uncertain writes. Cancellation
  and approval changes stop retries. All 370 frontend unit tests, the three
  connected-browser journeys (including an injected busy refusal), both builds
  and contract checks pass. The integrated backend run passes 295 tests with two
  Windows symlink-privilege skips. The 26 local-browser checks also pass.

- Pulled the S12/S13 workflows from `82c1006` and retained the capacity work.
  That main revision's four Python CI jobs passed; its dashboard job failed
  discovery-report contrast because the expanded fixed sidebar overflowed its
  dark surface. An independent sidebar scroll surface fixes this. The new
  1280 × 600 footer/navigation regression failed before the fix and passes after
  it; all 365 frontend unit tests, 26 local browser tests, three connected-browser
  tests, contract checks and both builds pass. An SDK integration test's observer
  now uses its approved 120-second discovery allowance instead of stopping at
  30 seconds while confirmations are still working. Product budgets and
  confirmation assertions remain unchanged.

- Protocol 2 retains the original 100-device overload failure and the later
  transport-headroom measurement: all 500 commands complete with correct
  ownership, but p95 6.92 s fails the unchanged two-second target. The 25-device
  run passes at p95 1.34 s. Browser session authentication, live-connection
  validation and command admission now share one FULL-durability transaction;
  readback shares its transaction with authentication. All 128 focused checks
  pass, including real coordinator crash recovery and atomic failed-commit
  rollback. See [capacity evidence](evidence-capacity-release.md).

- The actual installed Start menu shortcut launched a fresh validation profile
  with spaces, completed first-run synthetic setup and a baseline run, and closed
  cleanly. The separate installed SDK worker smoke check passed. Visual inspection
  found that the Local execution run list hid its export actions at 960 × 800.
  A scroll surface with keyboard-focus reveal fixes this; all 23 native GUI cases
  and 23 packaging checks pass. The fixed installer preserves all eight existing
  profile files, matches 196 first-party sources and verifies 6,282 bundle files.
  Its installed SDK worker and read-only saved-result checks pass. The fixed
  shortcut launched, but the user stopped Computer Use with Escape and chose
  continued work without window control. Visual export/reopen acceptance remains
  incomplete; the validation companion stays open. See the
  [scoped installed shortcut record](validation/s3-installed-shortcut-20261029.json).

- S8–S10 work adds bounded evidence transport without persisting recordings in
  coordinator SQL, local evidence export/removal and quotas, aggregate operations
  monitoring, capacity limits, a disposable multi-user benchmark and signed
  installer/update tooling. Existing approvals do not gain evidence access.
- The final 25-device benchmark preserves the two-second target: 500 commands,
  p95 1.56 s on Python 3.12 and 1.39 s on Python 3.14. Reply authentication,
  activity and receipt persistence share one explicitly FULL-durability commit.
  Failed persistence rolls back activity too. The earlier 2.36 s Python 3.12
  failure and 2.38 s contended run remain recorded beside passing isolated runs.
- The owner deferred signing/tester details. The installed release policy keeps
  publisher pins empty and the feed unset, so update delivery stays disabled.
  Native metadata review, bounded download, cached candidate recovery, closed-app
  helper, backups and compatible rollback have local fixture/bundle proofs.
  See the [implementation and
  acceptance scope](evidence-capacity-release.md) and [beta record](private-beta.md).
- The initial [validation receipt](validation/s8-s10-checkpoint-20261029.json) records
  3,300 passing full-suite tests, ten optional skips and one corrected capability
  assertion with a passing final rerun. Python 3.12 workflow/deadline checks, real
  HTTPS/WSS Chromium review, private runtime/SDK/synthetic/desktop checks and an
  unsigned validation-only installer compile also pass. Phase completion gates
  remain separate from these local proofs.
- The [recording/update follow-up](validation/s8-s10-followup-20261029.json)
  records the 60-second live CARLA recording review, 340 frontend tests, a broad
  3,338-test Python pass (ten optional skips), and subsequent focused native
  update/cache/recovery checks. The fresh bundle verifies 6,280 files and 194
  matching first-party modules. Its validation-only installer is **NotSigned**;
  that checkpoint claimed no signed release, native installation or external beta.
- A later [native installer lifecycle](validation/s10-native-lifecycle-20261029.json)
  passed install, first-run baseline/SDK execution, running-app repair refusal,
  closed-app repair and data-preserving uninstall/reinstall on this laptop.
  It exposed and fixed an ownership-marker deletion that blocked reinstall after
  a retained repair copy. The fixed cycle preserves every profile byte and
  reopens both results. Validation registration/active runtime were removed;
  the profile and recovery evidence remain. The artifact is still unsigned and
  real signed upgrade/rollback plus independent beta gates remain open.
- The goal is blocked on the owner's deferred signing identity, independent test
  PCs and deployment configuration. The [release gate audit](validation/s8-s10-release-gates-20261029.json)
  preserves the local validation scope; the overall goal is not complete.

- S7 now installs a Windows x64 PlanT CPU pack through the Companion, using a
  separate Python interpreter and pinned, size/hash-verified package assets.
  Imports and pretrained inference are checked before local registration. The
  teaching starter needs no download. Environment repair/removal excludes active
  workers; imported models, results and the immutable core are preserved.
- The CPU catalogue and original notices ship in the wheel/portable package.
  OpenCV is now a pinned core simulation dependency in the portable inputs so
  CARLA can produce the checkpoint's required observed road raster. Synthetic
  execution is rejected explicitly for this pack. Hosted policy is unchanged.
- The combined model, worker, Companion, packaging and native GUI suite passed
  124 checks. A visible native layout/scrolling review passed. Real inference
  and private-package/CARLA acceptance are recorded with their limits in
  [S7 environment validation](validation/s7-environment.md). No independent
  computer or public release is claimed.

- Started S7 on `codex/s7-managed-ai`. The desktop now exposes PlanT weights in
  **AI models**, reachable from **Manage AI…** beside the existing Agent selector.
  Interrupted transfers retain owned partial bytes; resumes validate the server's
  range and rehash the entire file before atomic publication. TLS and hostname
  verification stay enabled, HTTP redirects are refused, downloads are capped at
  the pinned size, and low disk space fails before transfer. Repair/removal retain
  unrelated/imported files and require the local execution runtime to be stopped.
  Background model work keeps the profile locked until it has actually stopped.
- Private Runtime K completed the real HTTPS weight workflow through native Tk
  callbacks: pause at 8,440,134 bytes, process exit, fresh process/profile reopen,
  honored Range resume, full pinned hash verification and explicit recheck. All
  176 shipped Python files match source and all 6,087 integrity files remain
  unchanged. Both interpreters pass the desktop workflow batch and deterministic
  close-poll regression; source transfers cover actual killed-process resumption,
  corrupt bytes, strict TLS, capacity checks and owned Windows junction/hardlink
  boundaries. The initial close-poll failure and a provenance-driver correction
  remain recorded in [S7 validation](validation/s7-managed-weights.json).
- The public model metadata pins PlanT weights to revision
  `e81b261f8b92b20225d020fe9b7a0470c1434d96`, independently of the adapted source
  revision. The fixed size and SHA-256 are unchanged. These controls neither
  deserialize the pickle checkpoint nor register an unprepared agent. The app
  distinguishes verified weights from a dependency environment and tested inference.
- An experiment with the immutable core runtime showed a naive venv still imports
  core site-packages ahead of its own environment. S7 therefore still needs an
  independently verified model runtime and dependency capsule; installing model
  packages into the Companion core is not an acceptable completion shortcut.
- The previous S6 checkpoint `2d9e784` passes all five jobs on both its branch and
  [main run 40422993339](https://github.com/bshwao/Poltergeist/actions/runs/40422993339).
  It is merged into GitHub and local `main`. The S7 changes require their own
  exact-commit matrix before merging.
- Reproduced a coarse-clock rounding defect in enrollment: a ten-second budget
  can become `10.000000000000057` when subtraction uses a tied clock sample.
  The strict worker correctly refuses that value before HTTPS. Remaining lock,
  process and socket budgets are now capped at the configured limit; the original
  absolute deadline and worker validation are preserved. Three regressions fail
  against the immutable baseline and pass after the fix. Native Runtime I fails
  the same fixed-clock cases, while fresh Runtime J passes all three.
- Both source interpreters pass 38 enrollment/transport regressions. Runtime J
  matches all 173 first-party Python sources and 6,084 integrity files, and passes
  normal native TLS/WSS/DPAPI consent, uncertain approval recovery, lost ACK,
  cancellation, suspension/reconnection, reopening and revocation. Its four
  finalization-boundary cases also pass. These fresh portable proofs are recorded
  in the [deadline and Runtime J record](validation/s6-deadline-roundoff.json);
  earlier installed Runtime I evidence remains scoped to its recorded payload.
- The previous Windows CI artifact contains two fixed worker-validation failures
  and two successful bounded preparation recoveries. That pattern is compatible
  with the reproduced rounding defect, but the original rejected input field was
  not captured. Private fixture diagnostics now retain the fixed validation code
  and bounded numeric socket budget without recording request data or secrets.
- Checkpoint `2515583` passes all five jobs in
  [run 40417249283](https://github.com/bshwao/Poltergeist/actions/runs/40417249283)
  and has been fast-forwarded into GitHub and local `main`, as requested. The new
  deadline fix and Runtime J require their own exact-commit matrix.
- Added four finalization-boundary cases, passing on Python 3.12/3.14 and private
  Runtime I. Actual SQLite writers are forced into both cancellation/finalization
  orders; independent readers see neither uncommitted result nor receipt, the
  original ACK remains stable, and a late cancellation never signals the next
  queued run. Actual process exits before/after result commit preserve the original
  receipts and surviving waiter. Source regression batches pass 25 checks per
  interpreter. See the [boundary record](validation/s6-finalization-boundaries.json).
- A crash after artifact publication but before SQL commit recovers the original
  run as failed once, with zero reported frames; uncommitted artifact files stay
  retained outside that failed result. A crash after commit preserves its five
  completed frames and original artifact references. Both retain the original
  nonterminal cancel ACK through a second restart. These are synthetic/private
  runtime proofs; physical/native CARLA and power-loss scope stay separate.
- All four full Python suites passed for `6a8377c` in
  [run 40414408904](https://github.com/bshwao/Poltergeist/actions/runs/40414408904),
  then its core jobs failed because diagnostic artifacts had already created the
  CLI's required-new output directory. The workflow now creates the evidence
  parent explicitly and gives installation validation its own fresh subdirectory.
  The exact Python stanza passes locally beside existing diagnostics, preserving
  them. The next matrix must validate the complete workflow again.
- Installed Runtime I into a fresh validation-only target and exercised its exact
  compiled profile, initially containing only the installer owner marker. The
  normal first-run synthetic callback, uncertain approval recovery, two-account
  isolation, lost ACK, cancellation, reopen/revoke and 102-second suspension pass.
  Setup verifies private native/GUI resources; shortcut metadata points to the
  compiled profile. Ordinary uninstall removes the validation runtime/registration
  and preserves all 13 profile files byte-for-byte. This does not claim actual
  shortcut invocation or visual/external-machine acceptance. See the
  [installed recovery record](validation/s6-installed-recovery.json).
- Extended the acceptance driver's secret scan to include the separate installed
  profile. The initial workflow/uninstall receipts remain retained with that scan
  gap explicit; a new installation/profile passed the complete expanded scan.
  Both Python versions pass 18 guard/installer tests, with one unavailable native
  symlink fixture skipped. Used/foreign profiles and normal installer identities
  are refused before the driver starts.
- Product checkpoint `55db36e` passed all five branch jobs in
  [run 40286537935](https://github.com/bshwao/Poltergeist/actions/runs/40286537935)
  before the requested merge. Its new `main` run
  [40409033693](https://github.com/bshwao/Poltergeist/actions/runs/40409033693)
  passed four jobs but failed Windows 3.12 during the second companion's enrollment,
  before the intended coordinator crash. The fixed public error does not reveal
  the underlying network/TLS cause. A scoped local repeat passes; the crash fixture
  now retains allowlisted exception categories and timings without request data
  or error text. A local 3.14 run also hit the absolute deadline during a pre-fault
  claim read; that separate failed receipt remains retained. Preparation now uses
  at most three normal review/resume attempts for transport/deadline errors,
  retaining the reviewed claim or saved credential. Changed reviews and refusals
  still fail immediately. Production deadlines and crash assertions are unchanged.
  Further matrix evidence is required; the underlying CI cause is unproven.
  Both Python versions pass all ten final crash/recovery and fixture checks. The
  [CI diagnostic record](validation/s6-ci-enrollment-diagnostics.json) retains the
  failed runs, scoped repeats, bounded preparation behavior and exact evidence.
- Runtime I matches all 173 current first-party Python files and passes 6,084
  manifest integrity checks. Normal native consent over real HTTPS/WSS recovers
  lost committed approval/cancellation replies, revokes only the saved binding,
  creates a distinct fresh pairing and completes the ordinary execution/cancel/
  reopen/revoke workflow. A 102-second process suspension reconciles on a new
  connection generation with one original job/receipt. A separate outside-checkout
  `pythonw.exe` probe confirms use of the private `python.exe` and exact bundled
  worker with hostile Python environment variables ignored. See the
  [enrollment and ACK checkpoint](validation/s6-enrollment-reconciliation.json).
- Source now bounds each enrollment HTTP exchange with one absolute ten-second
  deadline and an isolated owned worker. Native blocked-input/DNS/TLS/header/body
  faults and cleanup ownership are tested separately; OS startup/termination
  limits and server-side uncertainty stay explicit. Credentials remain in
  anonymous pipes and HTTPS headers.
- Added **Cancel saved approval** to the normal companion UI. The coordinator
  atomically fences an uncommitted approval or revokes only the exact saved
  binding. Lost replies and failed protected-record removal stay retryable.
  Native Tk/DPAPI and service/API checks pass on both Python versions.
- Fixed cancellation ACK drift after offline completion. Schema 6 stores its
  original terminal snapshot in the acceptance transaction; replay never
  substitutes the later run state. Unknown legacy snapshots fail closed while
  preserving the original receipt and authorized result access. A real TLS test
  now completes cancellation offline before the first lost-ACK redelivery.
- Earlier checkpoint `58b77b4` passed all five GitHub jobs in
  [run 40263788540](https://github.com/bshwao/Poltergeist/actions/runs/40263788540).
  Runtime H's earlier proof remains scoped to its recorded source; the newer
  `55db36e` branch result and subsequent `main` investigation are recorded above.
- Private Windows runtime H includes 171 first-party Python files from its
  recorded checkpoint and passes the normal TLS/DPAPI/Tk consent regression. Its isolated
  packaged interpreter also passes a real CARLA process-loss witness: two orphaned
  vehicles stay quarantined, another profile refuses the episode, and a verified
  test-server reset permits a fresh 11-frame run while the original stays failed
  once. Cleanup restores asynchronous settings and removes only the owned test
  simulator. See the [packaged checkpoint](validation/s6-packaged-recovery.json).
- An opt-in native Windows suspension test pauses only the disposable packaged
  companion for 102 seconds. The owner sees offline status without artificial
  last-seen activity; resuming creates a new connection generation, reconciles a
  queued result and preserves the original ACK with one local job. The full
  consent/cancellation/revocation regression also passes afterward. Physical PC
  sleep and actual NIC failures remain separate unverified gates.
- The first follow-up CI run failed a normal-reply fixture that requested Stop
  during dispatch and still expected a socket reply. The normal fixture now stops
  after its reply; a separate case asserts Stop suppresses a pending reply. Both
  Python versions pass 82 contract/relay checks. The correction is `3b88642` in
  [run 40262645583](https://github.com/bshwao/Poltergeist/actions/runs/40262645583);
  its full matrix result must be checked separately from these local checks.
- Fixed expired relay sessions accepting buffered frames after a scheduling gap:
  both endpoints check after receives, command delivery checks freshness again,
  and Stop prevents dispatch of a frame returned afterward. Read-only heartbeat
  validation no longer manufactures a computer's last-seen activity. Seven new
  regressions failed before the fix; native TLS and deadline repeats pass.
- Real coordinator processes now crash before/after execute and cancellation
  ACK commits in the fault suite. Two accounts/companions reconcile the exact
  original ACK with one owned run and no work in the other queue. Repeated
  coordinator loss also preserves cancellation completed locally while offline.
- A real companion process crashed after durable running state, leaving native
  vehicles and synchronous settings. Another profile was quarantined. Restarting
  only the dedicated test server allowed a fresh baseline while the original
  job remained failed once; a healthy live owner also excludes another profile.
  Direct known-actor RPCs replace an initial weak frame-zero observer check.
  Recovery now waits for a valid natural asynchronous snapshot before declaring
  a world empty. See the [follow-up receipt](validation/s6-relay-native-recovery.json).
- S6 checkpoint commit `62b9623` passes all five GitHub jobs in
  [run 40221608654](https://github.com/bshwao/Poltergeist/actions/runs/40221608654).
  Follow-up source changes have separate local evidence and require their own CI.
- Assigned S11–S19 to the design/adoption milestones, Discovery/Analyst/Regression
  and sensor-driving agents, plus Hugging Face/OpenAI/GitHub integrations, at the
  user's request. The main roadmap now gives each a deliverable, dependencies
  and completion gate. S0–S10 identifiers are unchanged and S6 remains current.
- Added CARLA endpoint OS leases independent of profile/database, with common
  loopback/resolved-address keys and durable unclean-episode quarantine. Cleanup
  failure retains ownership; process loss does not silently label the world
  clean. Recovery refuses active/dirty episodes without verified reset or
  deliberate inspection. Both Python versions pass 139 focused checks with one
  unavailable symlink fixture skipped. A real normal-runtime website CARLA run
  passes and restores its original actor IDs and world settings.
- Added actual worker process-loss tests proving interrupted claimed runs fail,
  original request IDs do not create another execution, surviving waiters recover,
  and cancellation acknowledgements remain distinct from final outcomes. The
  full S6 fault matrix remains open. Earlier failed fixture attempts are retained
  in the [S6 checkpoint receipt](validation/s6-ownership-recovery.json).
- The browser now also completes a real CARLA 0.9.16 baseline using the normal
  companion runtime: Town10HD_Opt, Low graphics, 0.5 measured simulated seconds,
  11 frames and a completed summary that survives reload. Coverage is partial
  and TTC is null; this is a workflow proof, not a safety benchmark. Native RPC
  verifies the original actor IDs and world settings were restored. Only the
  CARLA process tree created for this check was stopped afterward.
- That live check found two issues: the quick-check recipe used an absolute
  lead position outside a driving lane, and JavaScript's integral numbers changed
  a template recipe hash when the worker later normalized them to floats. The
  quick check now uses existing map-relative template placement. Execute commands
  pass the same scenario normalization before hashing/admission; a real-worker
  regression verifies that retries still create one job. S0 preset definitions
  and the baseline controller remain unchanged. Both failed live attempts are
  retained. See [live browser evidence](validation/s5-carla-browser.json).
- GitHub run [40176474002](https://github.com/bshwao/Poltergeist/actions/runs/40176474002)
  passes all five jobs for the first S5 commit `f69a970`. That includes the
  production hosted browser proof and the full Windows/Linux Python 3.12/3.14
  workflows. The subsequent live-check fixes require their own CI result.
- Added the separate S5 website build at `/app/`: account sign-in/creation,
  pairing with local approval, owned-device availability, thirteen starting
  recipes, baseline experiment configuration, cancellation and measured results.
  The original local dashboard keeps its own entry point and transport.
- Browser traffic uses only the configured same origin and fixed `/v1` routes.
  CSRF stays in memory; passwords and pairing codes clear on submission.
  Server history checks current ownership, generation and per-operation grants,
  with stable bounded pagination. Static serving is opt-in and serves an
  immutable bounded build under strict CSP, with no API fallback.
- The production-build Chromium proof passes with two separate accounts and
  actual source companion controllers: pairing, owner denial, lost HTTP response
  and same-identity retry producing one run, reload, cancellation, pause,
  offline stored results and revocation. Desktop/390-pixel layouts were visually
  reviewed. The proof is synthetic and uses a fixture browser certificate
  exception and memory-only fixture credential stores; it does not establish
  public TLS trust or packaged/DPAPI acceptance for S5.
- All 333 frontend tests and both production builds pass. The first browser
  assertion incorrectly expected measured TTC; it now asserts null and zero
  separately. The next pass found that a second launch left the first result
  selected; acceptance now selects the new run. Both earlier failure artifacts
  are retained locally. See [S5 evidence](validation/s5-hosted-dashboard.json).
- Added desktop Connect/Disconnect and an unchecked consent box beside the
  approved account, device, permissions and limits. The controller checks that
  exact protected binding before enabling the session. Disconnect/Stop/Close,
  reopening and changed pairing clear consent; startup and polling never connect.
- Moved each TLS connection onto one event-loop owner. Native checks retain
  strict certificate/hostname verification and normal session-ticket negotiation.
  Stop/write deadlines abort only the captured connection; slow DNS cleanup
  retains the runtime/profile lease. All 37 transport/lifecycle cases pass on
  Python 3.12 and 3.14, including failed startup and cancelled opening races.
- Private build G passed the combined native Tk consent, DPAPI and HTTPS/WSS
  proof through the normal controller, with two accounts and two process launches.
  It checks all 168 first-party sources, 6,079 manifest files and 99 bundled
  import paths per process. Unchecked sessions deny all new companion operations;
  Stop/Start and reopening require fresh consent. Lost acknowledgements keep one
  run; queued/active cancellation, durable readback and revocation pass.
  The first bootstrap deadline failure and successful instrumented repeat are
  both retained in the [desktop consent receipt](validation/s4-desktop-consent.json).
- An isolated validation installer for G also passed native setup, the same
  two-account consent proof from its installed version directory, and default
  data-preserving uninstall. The proof used a fresh custom data profile; it did
  not launch the installed shortcut or exercise the compiled default profile.
  Both companion processes exited cleanly, the validation registration/runtime
  were removed, and profile/evidence data remain available. See the
  [installed consent receipt](validation/s4-installed-consent.json).
- Controller tests pass 43 cases on each Python version; native Tk tests pass
  14 on each. The updated normal-controller two-companion TLS proof also passes
  on Python 3.14. Hidden callback checks make no visual or physical-input claim.
- The additional full local run passed 3,045 tests with 35 optional skips and
  three registered-agent integration failures. Original records show two valid
  Close acknowledgements followed by process-exit deadline exhaustion, and one
  history observer expiring before its intended failure result became visible.
  The integration registrations now request a ten-second close budget and that
  observer has sixty seconds with last-state diagnostics. Production deadlines
  and dedicated timeout/termination assertions are unchanged. This earlier run
  remains recorded as failed; all 142 affected comparison, behavior, registered
  execution and lifecycle tests passed on Python 3.12 and 3.14 after the fixture changes.
  Final focused and GitHub results are separate.
- Added the private S4 relay and command boundary: closed message types,
  authenticated/fenced connections, owner and scope checks at each boundary,
  bounded queues/heartbeats, durable command outcomes and revocation.
- Added migration 5 for local remote receipts and independent public projection
  revisions. Submit and cancel receipts share the worker transaction; a retry
  cannot commit a second tentative simulation/job.
- Added explicit baseline-only result summaries with null/coverage preservation,
  fixed errors and evidence availability. Local paths, snapshots and arbitrary
  diagnostics never form the public response.
- The source TLS execution proof passes with two accounts and two started
  companions, an intentionally lost acknowledgement, one original accepted run,
  scoped results, cooperative cancellation, swapped-identity denials and revoked
  credentials after coordinator restart. Alice's worker executes; Bob's stays
  empty. Normal startup keeps remote requests disabled. See the
  [relay validation receipt](validation/s4-relay-prototype.json).
- Private build F passed the packaged DPAPI/TLS/relay/worker proof across two
  process launches with one profile and two account sessions. Lost acknowledgements
  retain one job, results survive reopening, and both queued/active cancellation
  and revocation denials pass. All 167 first-party sources and 6,078 manifest files
  match the frozen bundle. This earlier proof uses a constructor-only private
  switch; build G above exercises the normal controller and native controls.
- The prior relay implementation passed 205 focused checks on Python 3.14.
  Dashboard code is unchanged in this follow-up; its prior 329 tests, contracts,
  typecheck and production build passed.

## Account/pairing foundation evidence

- Added a separate coordinator with explicit storage/configuration, bounded
  account authentication, revocable browser sessions and CSRF boundaries.
- Added local pairing approval, durable owner/grant creation, hashed server
  credentials, current-user/profile protected Windows enrollment, retry/restart
  recovery and owner-scoped revocation. Browser claim alone grants no access.
- Added desktop Connection controls for the saved HTTPS server, pairing code,
  account/permission review, approval/denial, resume and revocation. Existing
  CARLA/setup configuration preserves the pairing origin, and public snapshots
  omit protected credentials. Remote execution is still disabled.
- Recorded foundation test/TLS/package scope in the
  [sanitized S4 receipt](validation/s4-pairing-foundation.json). This does not
  establish a public deployment or complete S4 remote execution acceptance.
- The current full Python 3.12 suite passed **2,802 tests with 35 optional skips**;
  five new coordinator-verifier cases passed separately on both interpreters.
  Python 3.14 passed 81 account/pairing/controller cases and all ten desktop cases.
  Dashboard tests passed 329/329 and the production build passed.
- A fresh non-editable wheel passed core workflows before installing its hosted
  extra. The separate coordinator then passed real Argon2/two-owner/revoke checks.
  The private companion bundle excludes hosted dependencies, matches all 160
  first-party runtime sources, and passed real TLS/DPAPI account approval and
  revocation through hidden native callbacks across two process launches.
- Final address-validation review found that rejected userinfo/port strings
  could appear in errors. Fixed parser errors and hidden rejected configuration
  input now keep them out of messages and logs. Follow-up checks passed 66 cases
  on Python 3.12 and 41 on 3.14. Rebuilt private bundle C passed the full native
  pairing/TLS/reopen/revoke check, plus three rejected-address callbacks using
  the normal companion log; configuration stayed unchanged and no sentinel leaked.

## Prior S3 work

- Added first-run CARLA detection and browsing, Low/Epic configuration, explicit
  start/reuse, strict 0.9.16 client/server checks, map listing and read-only
  hardware/disk observations. Synthetic-only setup is an explicit choice.
- Added a pinned Inno Setup build, private per-user install, native runtime checks,
  repair/uninstall shortcuts and optional desktop/login startup choices.
- Preserved profile data through repair and ordinary uninstall. Explicit data
  removal requires an installer-owned, exact-path profile with no linked content
  and no active profile/database lease.
- Isolated GUI regression cases into individual application processes after a
  full-suite Tcl lifetime failure. The subsequent full suite passed **2,730 tests
  with 35 optional skips**. The earlier failure remains in local evidence.
- Native validation on this laptop has exercised installed synthetic execution,
  persisted results after reopening, damaged-file repair, refusal while the app
  is running, default data retention, explicit owned-profile removal, and shortcut
  opt-in/opt-out. These are separate from the external-machine gate.
- The installed setup/start/run/export callbacks completed a two-second CARLA
  baseline experiment on `Town10HD_Opt` with Low graphics and 41 telemetry frames.
  The finalized result survived reopening, world settings/weather were restored,
  and the supervisor verified cleanup of only its newly created simulator tree.
  The first application check passed but its supervisor could not observe an exit
  code; that failed receipt was retained. A native-handle observer was tested with
  exit codes 0 and 7 before the complete live check passed with exit code 0.
- Review found that runtime identity must cover all bundled dependencies and
  repair must handle unexpected files. Identity now uses the full bundle manifest;
  repair preserves the previous runtime separately before extracting a clean copy.
  Native verification passed: damaged files were restored, unexpected files were
  retained outside the exact active runtime, and every profile file was preserved.

The [sanitized S3 validation receipt](validation/s3-installer.json) records exact
private installer/bundle identities, test scope and remaining gates. The normal
private installer is separate from the isolated native-test installer.

## GitHub validation

The consent and single-owner TLS implementation
`26331fbcb6ada614baf0059d669aeec7cb6289f0` passed all five jobs in
[run 40140867479](https://github.com/bshwao/Poltergeist/actions/runs/40140867479),
including each full Python suite and the isolated non-editable core/coordinator
wheel checks. This run follows the scoped fixture corrections described above.

The relay implementation `ba8c6ddd625aa1c294b5bf4c5e72c3ab706691c8`
passed all five jobs in
[run 40064187930](https://github.com/bshwao/Poltergeist/actions/runs/40064187930).
An additional local full run passed 3,015 tests with 35 optional skips and one
native TLS handshake failure. Further instrumentation reproduced a completed
client write with no HTTP request received, while both TLS reader threads
waited. Controlled ticket/TLS comparisons and upstream threading guidance point
to concurrent SSL I/O, so the follow-up moves TLS onto one event loop. This
local failure remains recorded; the green GitHub run does not erase it.

The earlier Windows 3.14 functional failures were cold-start deadlines in the
test harness. Docker configuration now has a 90-second test deadline; API worker
polling has 30 seconds and includes the last observed state on failure. Production
deadlines were unchanged. All five jobs passed for `2318b3d` in
[run 39883641192](https://github.com/bshwao/Poltergeist/actions/runs/39883641192).
The complete S3 commit `7cda315179f9829a133ae8d80655d988acb5a816` also passed
all five jobs in [run 39923801579](https://github.com/bshwao/Poltergeist/actions/runs/39923801579).
Each run validates its recorded commit; the S4 branch requires its own checks.

The first S4 run for `2ce3e42`,
[39954176546](https://github.com/bshwao/Poltergeist/actions/runs/39954176546), passed
the dashboard and both Ubuntu jobs. Its two Windows failures were in existing
test harnesses: the first Compose configuration invocation exceeded 90 seconds
(the five later Compose checks passed), and a synthetic desktop completion wait
exceeded 30 seconds. The latter case passed unchanged locally on Python 3.14;
the generic worker-close message did not establish a CARLA/native call.

The follow-up keeps those checks and assertions enabled, allows bounded Windows
Compose startup and desktop completion time, and adds stage/state/thread
diagnostics for a future GUI timeout. Production deadlines are unchanged.
All eleven isolated desktop cases passed again on Python 3.12 and 3.14 after
the harness change. This local success does not identify the CI stall's cause;
the next runner failure, if any, must be investigated using its captured state.
Docker is absent locally, so its six parser checks remain explicitly skipped
here and require the actual CI runners. Follow the
[S4 branch workflows](https://github.com/bshwao/Poltergeist/actions?query=branch%3Acodex%2Fs4-hosted-pairing)
for each newer commit's result.

## October 30 — S12/S13 implementation and validation

The local and connected dashboards now include Guided lab and Discovery. The
first-run flow leads from a chosen illustration to one explicit run, measured
outcome/coverage, actual frame highlights, existing full evidence/printable
reports and optional consented feedback. Saved suites retain definitions and
revisions; each launch freezes its own matched cases/seeds/controller order.
Reports keep scenarios separate, preserve observed/missing denominators and link
every execution. Confirmed discoveries can be saved as suites or downloaded with
their exact recipe, settings, snapshot and source evidence.

Discovery proposals are pure preflight. Every candidate is frozen before review;
approval binds the displayed SHA-256 fingerprint and saved revision. All children
use the existing serial worker and transactional journal. Negative/failed/unknown
trials consume budget. Confirmation uses separate exact-recipe executions and
does not count the search observation as a repetition. Cancellation, interruption
and restart preserve spent executions and the original absolute deadline.

The negotiated companion channel retains owner/device/generation scope and
durable local mutation receipts. It rechecks consent and policy before each new
child, includes optimized children in remote queue limits, and preserves evidence
ownership after deleting a suite definition. Its twelve-execution baseline cap
and normal evidence consent remain explicit. The coordinator does not persist
experiment payloads or evidence. Schema 7 adds the documents/receipts; new release
metadata advertises support through 7, while omitted fields in older signed
metadata retain their original schema-6 interpretation.

Validation: 365 frontend unit/client/component tests, all 25 local browser cases
and all three real HTTPS/WSS hosted browser scenarios pass, including desktop
and 390-pixel WCAG audits. Both production builds and generated-contract checks
pass. The complete Python run recorded 3,388 passes, eleven schema-6 fixture/API
expectation failures and ten explicitly skipped optional-model checks. All
eleven failures were corrected and rechecked successfully; the final focused
run passed 145 cases, including current contracts, strict consent, suite history,
registered agents, approvals and the affected update lifecycle. The additional
schema-seven release-metadata case also passes. The optional torch/scipy/cv2
and pretrained-weight checks remain outside the core environment.
Final boundary rechecks passed 116 remote execution/receipt/relay cases, including
an injected receipt-capacity failure proving that guided acceptance rolls back
the simulation, native receipt and lab receipt together. The restored first-run
scene and permanent suite comparison links also pass browser reload checks.

Two isolated live CARLA plans each allowed at most three executions, 24 reserved
simulated seconds and 300 wall-clock seconds, with one search candidate and two
required matching confirmations. The first started the local simulator on Low
graphics; the second reused the listener. Each submitted one candidate, which
failed the bounded 120-second RPC/startup-readiness check. Each complete journal
reports zero confirmed failures and one unknown, with no fabricated contact or
confirmation evidence. Artifacts are under `validation-evidence/s12-s13/` in the
isolated `ca70d2bb-13b1-4d12-bf8b-ea137145eb02` and
`d3586d93-337c-463c-99f6-61324ad1becd` directories. This is startup-fault evidence;
successful CARLA driving confirmation is not established by this check.

Automated checks found and verified fixes for lost-response/late-import handling,
protected suite drafts, changed agent assets, approval-policy consistency, remote
queue accounting, schema-compatible updates and mobile navigation overflow.
These are engineering findings, not claims of new-tester feedback. S12's human
adoption gate remains open; the [acceptance guide](guided-experimentation.md#acceptance-record)
states the tasks, feedback and verified retest needed to close it.

## Remaining practical gates

The private installers are unsigned. Clean-machine installation, native platform
support, licensing/redistribution decisions, visual first-run inspection and an
external tester remain open. Windows sign-in obscured the latest desktop preview,
so automated callback tests do not constitute a completed visual inspection.
No public hosted service is available. Authenticated remote control has been
validated only on private test infrastructure; the delivered S3 installer is
unchanged.

Visual design, guided workflows, experiment agents and external connections are
numbered S11–S19 in the [main roadmap](scalability-plan.md), with supporting
[product impact notes](product-impact-proposals.md). S11 is in progress; S12 has an open human-adoption gate after its application delivery; S13's private implementation is locally validated; S14/S15 have private review implementations; S16/S17 have locally validated private integrations; S18 has an optional local implementation with live-account acceptance open; S19 has a local publishing implementation with live App/CI acceptance open;
existing S0–S10 identifiers and completion gates are preserved.

## November 1 — S16/S17 completion review and model-panel polish

Reviewed `main` at `86d89f0` against the S11–S19 roadmap and the existing
packaged camera/Hub validation. S16's AIM camera CPU integration and S17's curated
public Hub lifecycle are implemented and locally validated; broader acceptance
and release gates remain open. Trained LiDAR is absent, and S18/S19 remain
planned. The [completion review](validation/s16-s17-completion-review-20261101.md)
lists the delivered scope and remaining gates for all nine milestones.

The native model panel now groups weight/source/environment actions in two
columns, explains the next preparation step and disables mutations/readiness
checks that require a stopped runtime. It uses the shared keyboard-aware scroll
surface. A new native test found ancestor focus notifications scrolling the
container over the focused control; the shared handler now scrolls only the
actual focus target. Removing a managed environment reports retained weights,
clears inference readiness and resets progress without certifying retained bytes.

Validation covers 263 focused source cases and seven distinct native cases after
the documented rechecks. Initial sandbox TLS/temp-directory restrictions, the
new undersized-checkpoint test's corrected expectation and the initial native
focus failure remain recorded. Both models' controls fit and scroll at 700 × 600
and 960 × 800; existing Local execution scrolling and protected account callbacks
pass. No pretrained inference, public-Hub download or CARLA drive was repeated.
The user stopped computer use before usable panel captures were established;
native installed-app visual and independent-machine acceptance remain open.

## November 1 — S18 optional local OpenAI assistance

The local Discovery and Evidence Analyst panels now accept questions through an
opt-in Responses API provider. Users inspect an exact redacted disclosure and
approve one bounded call. A separate SQLite journal reserves daily call/output
limits before network access and prevents retry spending after lost responses,
concurrent approval or restart. Loopback admission and the unchanged remote
command allowlist keep external disclosures outside paired-account/device scopes.

Strict tools select scenario/failure policy or disclosed observation IDs, or
decline. Discovery remains an ordinary frozen plan with a separate execution
approval. Analysis retains original verified wording, measurements, references,
source hashes and missing coverage. No model-written factual claim, arbitrary
code, shell access or simulation launch is accepted. Configuration is disabled by
default and no real provider credential was available for a live call.

The [S18 validation record](validation/s18-openai-assistance-20261101.md) records
30 S18 Python checks, 161 broader passing cases, 386 frontend checks, both builds,
contract drift checks and three desktop/mobile browser journeys with full-page
automated accessibility scans. The initial disclosure keyboard-scroll failure was
fixed. The broader registered-agent discovery case still fails its 30-second SDK
load deadline; both failures remain recorded and no SDK deadline was relaxed.
The explicit assistant browser fixture uses its own saved baseline evidence,
leaving the normal SDK installation checks intact. See
[OpenAI assistance](openai-assistance.md) for configuration and supported scope.

## November 1 — S19 local GitHub regression checks

The local saved-suite regression review now offers exact-commit GitHub Checks
publication, with a CLI for a trusted CI handoff. Both frozen registered packages
and declared external-model pins must match immutable Git objects. The user
selects private evidence, inspects the exact outgoing JSON and approves its
digest before publication. Runtime/configuration and reproduction limits remain
explicit. Pending/unknown coverage cannot become a green check, and each
policy/candidate has its own check context.

A separate durable journal reserves publication before the network write,
enforces daily attempt limits and supports read-only reconciliation after lost
responses or restart. Identical remote checks can be recovered by deterministic
identity; independently concurrent publishers still require a shared journal or
CI concurrency. Explicit repository-scoped App credentials are required. The
hosted relay exposes no publishing actions, and the integration is off by default.

The [S19 validation record](validation/s19-github-reporting-20261101.md) records
177 passing Python cases, 393 frontend checks, both production builds, generated
contract checks and three desktop/mobile browser journeys with full-page
accessibility scans. An aliased preview policy and an incorrect browser-fixture
HTTP status were corrected with their failures retained. No App configuration
was available and no live GitHub check was published. Live App/branch-protection
acceptance remains open; see [setup and operational limits](github-reporting.md).

## November 2 — Repository polish and full regression review

The local dashboard now loads pages on first visit, reducing entry JavaScript
from 537 kB to 243 kB and removing its chunk-size warning. Visited drafts survive
navigation; a failed page import leaves other pages available and offers a
deliberate reload with an unsaved-edits reminder. Keyboard outlines and selected
controls use the shared palette, including Windows forced colors.

OpenAI approval binds the reviewed digest, so a changed preview cannot retain
consent. Integration requests now settle after cancellation/timeouts even if a
transport ignores its signal. Late replies remain fenced and no automatic send
or publication retry was introduced. The private assistant journal/sidecars are
ignored by Git. Browser launchers reuse the project's Python environment, CI
explicitly runs the optional integration consent journeys, and `make check`
builds both dashboards. Current setup/dashboard/API/architecture guides were
updated and relative file links checked.

The [validation receipt](validation/repository-polish-20261102.md) records
**3,616 passing Python tests** (10 optional dependency/weight skips, five retained
JUnit metadata warnings), **397 frontend tests**, **33 normal local browser
journeys**, **six optional integration journeys** and **three hosted journeys**.
Both builds, contract drift checks, dependency checks and static diagnostics pass.
The previously failing registered-agent discovery case passes in this run without
changing its deadline. Native/independent-machine visual review, live provider
acceptance and release gates remain open.

## November 2 — S1–S3 local completion

The owner requested completion through S3 using this PC only. The Companion now
offers a two-second **CARLA installation check** based on the map selected in
Setup and symbolic road placement. Loading selects baseline/CARLA without
running it; the original synthetic recipe is refused in live mode. Setup and
portable documentation explain the selected map, existing-server behavior and
explicit Run step.

Two fresh offline portable builds are byte-identical. A relocation outside the
checkout passes with a system-only PATH and hostile Python environment variables.
Installed synthetic/SDK callbacks, exports/imports, diagnostics and reopening
pass. The installed controller completes a real two-second CARLA 0.9.16 baseline
on Town10HD_Opt with 41 frames, JSON/HTML exports, preserved history, restored
world state and unchanged integrity for all 6,329 bundle files. The focused
source suite passes **86 tests**.

A fresh install followed by repair exposed a flaw in the earlier recovery-marker
fix: Inno had recorded the marker deletion before recovery existed. Cleanup now
decides during uninstall and restores the exact owned marker if an older log
deletes it. Eight actual installer lifecycle steps pass, including that older-log
case, maintenance repair, reinstall and fresh uninstall without recovery. All
25 test-profile files remain byte-identical. The failed original QA folder and
logs are retained; no historical human verdict was changed.

The [local completion record](validation/s1-s3-local-completion-20261102.md)
and [JSON receipt](validation/s1-s3-local-completion-20261102.json) identify the
current unsigned portable and normal/validation installers. Independent-machine,
external-tester, support-matrix, redistribution and signing gates remain open.
After the owner granted Computer Use access, the packaged Companion passed
interactive first-run setup, synthetic and real CARLA runs, report export and
history restoration after closing and reopening on this PC.

## November 6 — acceptance evidence and isolated QA merge

The named QA installer/package change `e761628` passed all five supported CI
jobs and was fast-forwarded into main after a fresh incoming-change review.
The twelve saved trained-model runs now also pass a read-only Analyst audit:
1,452 frames, 48 exact citations, matching report JSON exports, 72 missing or
contradictory evidence probes on private copies, and unchanged source artifacts.
No additional simulation or renewed execution budget was used.

The tester confirmed the clear-case peak-deceleration regression (3/3 pairs,
mean about +3.667), unavailable severity/default-policy inconclusive result,
JSON download and persistence across browser refresh. One native candidate and
its partial Analyst report also match the tester's observations. Following its
link selects the expected peak frame/time and deceleration. The tester verified
the first decision and inspected its camera and LiDAR inputs. A separate audit
checks all 2,904 raw samples and the origins of 348 held fusion predictions.
Signing/feed, first-time and visual acceptance, remaining manual journeys and
live S17–S19 integrations remain open. The owner reports no live provider
accounts are set up. [Human report](HUMAN_TEST_REPORT.md)

The tester's separate Epic suite stopped twelve times at the Town03 map check.
The dashboard now exposes execution counts and links to a failed attempt.
Loading Town03 on the owned server allowed a standalone wet dusk TransFuser
confirmation to complete with 121 frames and 8.02 m of ego displacement. The
first cancelled diagnostic and failed suite remain in the evidence record.
All 402 frontend tests and the production build passed. [Recovery details](validation/s10-s19-acceptance-20261105.md#november-6-live-suite-failure-and-recovery)

## December 4 — follow the launched run on the scenario page

The scenario launch screen now follows the accepted run's current progress and
terminal status. Execution errors appear there, and a failed read labels the
last confirmed status. Users can refresh the status or follow the existing
run-detail link. The original acceptance receipt keeps the submitted identity
and settings. This addresses the reported lack of dashboard updates while
using the existing serial polling and revision checks. All 404 frontend tests
and the production build pass. The human retest is pending.

## December 8 — inspect the actual launch settings

The scenario launch action and acceptance receipt now show the actual map,
seed, duration and initial ego speed. The receipt retains its frozen run values
after a new draft is edited. This addresses the ambiguity observed when Test B
was named seed102 but initially ran with defaults. All 405 frontend tests and
the production build pass; scoped light/dark layout and accessibility checks
cover four widths. Human retesting remains open.

The corrected human Test B, `52bedabb-2bcc-4715-bf39-ab8bac1fd87f`, has the
planned seed 102, duration 10 s and initial ego speed 8 m/s. The tester's
screenshot confirms admission and live completion; API reads confirm the exact
saved recipe and 201 frames. The earlier default run and another matching
completed run are preserved. Detailed human settings/event/outcome review is
pending. An isolated rename-and-copy check could not reproduce the reported
save/name problem, which remains unresolved rather than assumed fixed.

The stopped local services were reopened against the same preserved databases.
The corrected B record is byte-identical to its December 6 receipt. S10 signing,
broader S11/S12/manual acceptance and live S17–S19 account gates remain open.

## December 8 — concise purple result review

`codex/purple-scenario-review` adds a shared light/dark purple palette and a
shorter run review after the tester reported repetitive information. Relevant
outcomes and distinct recorded responses lead the page; raw measurements,
alternate clocks, diagnostics and inspection tools remain expandable. Display
values are rounded without changing stored measurements, nulls, evaluation or
controller behavior. Exact citations open the appropriate drawer with keyboard
focus and a return action. The printable HTML follows the same hierarchy and
retains its complete machine-readable snapshot.

All 416 frontend tests, 109 report tests, both production builds, generated
contracts, 62 local browser cases and three hosted browser cases pass. Two
pre-existing opt-in browser cases remain skipped. Saved B's compact view passes
full-page automated accessibility/overflow checks at four widths in light and
dark appearance; its offline HTML passes at desktop/phone widths and with
details expanded. The browser and export checks preserve the original B record
byte for byte and submit no new human experiments. The private standalone
bundle also verifies 6,338 file hashes, all 235 first-party modules against the
current source and the new report renderer. This is unsigned private QA, not
trusted-release or installed visual acceptance.

B14–B21 now retain the tester's actual status/settings/outcome/event/frame and
HTML/JSON observations. An independent read-only audit checks all 201 telemetry
frames and 200 decisions. Those observations apply to the earlier display;
new-summary retesting, CSV/reopen/native variants and the remaining S10–S19
gates remain open. See [H06](HUMAN_TEST_REPORT.md#h06--repetitive-result-information-and-visual-overload)
and the [presentation receipt](validation/purple-scenario-review-20261208.json).

GitHub's opt-in assistant journey then exposed one remaining old navigation
assumption: it clicked Analyze while the new evidence drawer was closed. The
test now follows Explore recorded evidence and Evidence Analyst first, retaining
every disclosure, selection, coverage and execution-count assertion. Its explicit
local provider-fixture rerun passes all six integration cases. This is controlled
integration validation, not live S18/S19 acceptance. The failed CI run is retained
in the presentation receipt.

## December 9 — independent acceptance rechecks

The tester confirmed the purple summary and both new exact-frame shortcuts.
At their subsequent request, verification continued independently rather than
through further click-by-click questions. The isolated browser passes actual
HTML/JSON/CSV downloads, full-precision/null snapshot checks, the original A page
boundary, B history reopening after reload and the exact saved recipe. Original
A/B records and the recipe/history responses remain byte-identical; no new
human-profile run or persistence write was submitted. The historical save/name
observation remains unreproduced, not silently marked fixed.

The new unsigned **Poltergeist Companion Validation PurpleReviewQA** installation
uses build `private-097b0e167c3fa77a` in its own install/profile paths. The native
dependency check and isolated three-controller synthetic workflow pass, including
all three report formats and persistence reopening. Its first-time profile still
contains only the installer owner marker. This is separate from trusted signing,
native visual acceptance and an actual first-time tester.

Ten isolated headless navigation/inspector cycles also complete without an
application error or write. After warmup, the sampled DOM stays at one document,
700 nodes and 180 listeners. Post-GC heap varies from 6.28 to 6.61 MB in that
short sample, so long-session memory stability is not claimed. Timings are for
development-server automation, not production input-to-paint or native/GPU load.

The S16 source-terms recheck retains pinned official documentation, the separate
CC BY 4.0 dataset notice and the ten-entry model-archive directory. No archive
license member or explicit grant for the exact released weights was established.
The checkpoint distribution gate therefore stays open. The
[scoped receipt](validation/acceptance-recheck-20261209.json) records all results,
probe corrections and remaining release/account/human gates.

## December 9 — native scene coverage and response-window correction

`codex/native-response-window-fix` records three new bounded S16 native checks:
AIM and TransFuser on an occluded pedestrian scene, then TransFuser at an
intersection. The initial supplied-route setup failure remains retained. The
follow-up uses only the three remaining admissions of the original four-attempt
ceiling: 30 simulated seconds completed and 356.109 aggregate execution wall
seconds, within the 600-second execution limit. Full managed-environment hash
verification precedes that execution clock. Earlier S13/S15 operations and
their budgets were not readmitted.

The saved-input audit checks 1,206 samples (437,645,312 bytes), 9,262,832 finite
LiDAR points and 1,200 decision-input references. Independent Analyst review
checks nine exact-frame references and 18 missing/contradictory-evidence probes
in private copies. Twelve browser viewport/theme checks pass. All three routes
time out after small ego movement; no navigation, avoidance or ranking claim
is made. The startup deceleration peaks precede the hazard commands. Full
records, provenance, performance observations and limitations are in the
[native receipt](validation/s16-cross-scenes-20261209.json).

Reviewing those pages exposed an analysis boundary bug: native timestep
roundoff excluded the nominal response-window endpoint and falsely marked all
18 channels incomplete. The small tolerance fix retains actual times and
witnesses, preserves genuine missing-evidence warnings and passes 89 focused
checks, including six new boundary cases. Reanalysis and JSON exports use the
same unchanged saved runs. The browser recheck removes the false response
warnings and retains the actual 200/201 traffic-rule coverage warning. See the
[fix receipt](validation/native-response-window-fix-20261209.json). This source
change requires fresh managed-environment preparation/registration before future
inference; historical environments and immutable registrations were preserved.

An additional isolated browser rename/validate/Save a copy/reload check passes
with seed 102, duration 10 s and ego speed 8, preserving its source recipe and
all prior executions. The earlier reported save/name failure remains
unreproduced rather than marked fixed. A main-API restart briefly failed under
a script-path import context; the repository-root launcher restored the same
database and healthy service. No user data was replaced. These are engineering
checks; remaining human, signing, checkpoint-distribution and live-account gates
remain open.

## December 10 — connected explicit routes after startup motion

`codex/connected-explicit-routes` fixes E08 using the original supplied routes,
not the earlier destination-only workaround. Inspection of the retained native
initial packet shows that the ego has already rolled about 0.2 m beyond its
first requested point. Further along the route, overlapping native roads can
project the same world position onto another lane; a locally plausible branch
can also diverge later. A single greedy lane choice therefore does not establish
connectivity through the complete supplied route.

The bounded validator now follows native directed waypoint edges through all
requested positions, retains alternatives until later positions disambiguate
them, and refines arc distance on curves. It verifies the complete original
corridor and reverse-connected startup prefix before beginning guidance at
measured progress. Valid caller offsets/elevation and immutable task inputs are
preserved. Rejections for backward/disconnected routes, nearby or stacked lanes,
non-driving edges and grass shortcuts remain covered. The focused selection
passes 168 checks, including 16 new cases; adapter/runner checks pass 83 cases
with four unchanged optional `cv2` cases skipped.

All five packaged CARLA 0.9.16 OpenDRIVE checks pass using the original routes
and saved initial poses. A separately bounded ordinary baseline regression
admits exactly one one-second Low/offscreen CARLA run in fresh storage:
`93cf5636-e116-4cee-8a6e-0fec6cc1ca20`. It completes with 21 telemetry frames,
20 decisions and 2.387 m horizontal ego endpoint displacement. The original
37-point recipe is unchanged; resolved guidance begins at the measured pose and
retains every future supplied point and the destination. World state is restored
and the owned server is stopped. The prior sensor-policy four-attempt batch and
S13/S15 operations are not renewed or readmitted. An invalid launch-probe field
was rejected with HTTP 422 before admission; its zero-record evidence is retained.

The first local correction passed unit checks but failed the real map and was
replaced before acceptance. Those failed probe results, exact source/record
hashes, preservation of the 46 prior engineering runs and all remaining human,
trained-runtime, hardware, signing and external-account limits are recorded in
the [routing receipt](validation/explicit-route-fix-20261210.json). Fresh managed
environment preparation is required before future inference against the new
source; no historical environment or registration was silently repaired.

## December 10 — current acceptance guide and saved native review

`codex/native-review-acceptance-guide` corrects a contradictory statement in the
manual model checklist: AIM uses front RGB, while the trained TransFuser model
uses RGB and LiDAR. Each selected model needs its own preparation and inputs;
managed CUDA remains unavailable. New checks must respect separately reviewed
limits rather than readmitting completed native plans.

The human report now leads with the current application-code checkpoint,
`08b90a7`, whose branch and main workflows both passed all five jobs. Its fresh
private portable build verifies 6,338 shipped files and 235 first-party modules,
passes five native-map route checks, and reproduces 18 saved response channels.
A new frozen managed TransFuser environment completes a three-decision synthetic
fixture with two learned predictions, consistent JSON/CSV/HTML exports and
result reopening. That fixture does not establish native driving or human
acceptance. The installed older QA copies and historical model environments are
preserved; source pulls do not update them.

The saved native review workspace is reopened on ports 5175/8011, separately
from the assisted A/B workspace on 5174/8001. A read-only isolated browser check
renders the completed two-case twelve-run comparison and the original
121-frame native candidate. All 46 earlier run rows and five operation rows are
unchanged, queues remain idle, providers are disabled and CARLA automatic
startup is off. No new simulation, provider call or manual observation was
created. The first probe's capitalization assumption was corrected against the
exact frozen registration labels in a separate retained probe.

The [current checkpoint](validation/current-review-checkpoint-20261210.json)
records these boundaries, package fingerprints and remaining signing/feed,
personal/hardware, checkpoint-permission and live-account gates. No milestone
is declared fully accepted by this documentation update.
