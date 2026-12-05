# Current State

## Current handoff projection — Issue #11

This compact projection is the current operational handoff. The detailed
chronology below is retained for traceability and must not be read as a second
Gate authority; durable historical evidence remains in Issues, PRs, CI, and
`spec/v2/evidence/`.

| Field | Current fact |
| --- | --- |
| Current development branch | `main` (maintained v2; renamed from `v2/bootstrap` under [#171](https://github.com/kinoko34077/dev_agent/issues/171)); former v1 is preserved at `v1/main`. The #171 P3 local/external consumer transition is still OPEN. Re-read live HEAD before any new development. |
| Historical documentation checkpoint (PR #168, not current HEAD) | `3cee87bea67ef58c1d865b190928f8ed91914bc1` (docs-only PR #168 on then-`v2/bootstrap`, kept as acceptance evidence; the current `main` HEAD must be read live). |
| Last accepted Provider and model-evidence implementation baseline | `07004e48bc1323ab6a68599380f4ade268f35fd6` (PR #166; contains PR #163 routing and exact no-charge corrections). Separate S1 Worker conformance PRs #164/#165/#167 were merged later and do not alter this Provider evidence baseline. |
| Latest implementation baseline | `07004e48bc1323ab6a68599380f4ade268f35fd6` is the **Provider/model-admission implementation baseline, not the full v2 branch HEAD**; later Worker PRs #164/#165/#167 are separate accepted changes. This Provider baseline connects existing Operation, DevFarm, Host dispatch, Planner, and Reviewer paths to exact current no-charge candidates before the 128-row bound and loads reviewed evidence by default. Missing benchmark/qualification does not by itself exclude bounded low-risk L1 proposal work. Exact billing, current text capability, quota, privacy, health, Host Verification, and formal Gate rules remain enforced. |
| Latest evidence baseline | **2026-11-03 snapshot, not a live 2026-11-09 eligibility check.** At capture: inventory 1,579 rows / 1,440 marked current; capability 569 / 481; external benchmark 101 / 38 (19 coding/planning); billing 34 / 34; qualification **0 / 13**. The configured no-charge proposal pool contained 76 exact identities (Cloudflare 29, Gemini 4, Mistral 27, OpenRouter 13, Vercel 3); 9 had exact benchmark aliases and 67 lacked them. **Formal L2 supply was 0 at that observation; present billing, capability, quota, privacy, health, qualification and runtime eligibility are unverified until refreshed by #81.** Historical evidence: `spec/v2/model_evidence/`, `spec/v2/evidence/`. These counts do not change the protected #11/#65 Gate. |
| Latest bounded-operation slice | `issue127-v2-provider-failure-continuity-r13-20261102` proves one real Provider-unavailable task stops without retry while an independent Gemma task proceeds through Host Verification, review, integration, and push. Separately, one bounded OpenRouter `:free` request completed through the existing Operation route at zero cost with no fallback; it proves only that exact L1 proposal route, not Worker Host Verification or Phase 8. Sanitized record: [`free-provider-operation-smoke-20261104.json`](../spec/v2/evidence/free-provider-operation-smoke-20261104.json). |
| Historical PR #168 document synchronization and separate S1 code scope | PR #168 was merged at `v2/bootstrap@3cee87bea67ef58c1d865b190928f8ed91914bc1` as a documentation-only synchronization of PRs #163/#166 Provider evidence. The later Worker output-mode conformance PRs #164/#165/#167 are distinct already-integrated code changes; they are not additional Provider eligibility or Phase 8 Gate acceptance. |
| Formal Gate | `D9_DOGFOOD=VERIFIED`; `D9_PRODUCTION_DEPLOYMENT=DEFERRED_NOT_READY`; `PHASE8_PREPARATION=PREPARATION_ONLY`; `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` |
| Current supporting work | PRs #150, #152, #153, and #155 / Issue #146 preserve deterministic Worker-feasibility blockers, expose bounded Host evidence to the upper planner, and provide an exact-source read-only reframe handoff without treating feasibility as a model failure. PRs #163/#166 / Issue #81 connect exact no-charge proposal candidates to the existing runtime and protect billing/capability boundaries. W1/W6 remain partial/unverified; the wider Phase 8 objective remains owned by #11 and is not promoted by these non-Gate changes. Current operational routing is projected by devflow Control #15 and owning Issues #127/#146. |
| Current source of truth | [`spec/v2/GATE_STATUS.json`](../spec/v2/GATE_STATUS.json), exact-head CI, owning Issues/PRs, and bounded Evidence files |

### 2026-12-05 Shared DeepSeek holiday and start-time policy

The existing Operation/ResourceControlPlane/ProviderDispatcher path uses the
common `kinotch-time-policy` package through PR #202. The earlier standalone
strict guard remains available through the compatibility import; the normal
DeepSeek paid start decision uses the user-approved provisional cutoff.
On ordinary weekdays new starts are blocked in UTC [00:45,04:00) and
[05:45,10:00); weekends (including makeup workdays) and verified Chinese
holidays are off-peak. Unknown holidays keep weekday restrictions; missing
pricing evidence denies. The 15-minute cutoff is not an upstream completion
or billing guarantee.

The existing dependency is pinned to execution-coordinator
`6ed5d50f7502057278a577b946f92c8021141dbe` (EC #265): verified annual evidence, independent exact-match API
recovery on official outages, and correction/ambiguity fences. An observed
external schedule conflict or unknown government notice stays unresolved
until verified central recovery, even when a later API response matches. Reviewed
immutable correction receipts prevent older annual evidence from reviving
holiday exemptions across restarts; initial receipts are empty. Positive
observations and expiry are not renewed by a negative-only proposal.
Explicit dates in the documented 2019 Labour Day and 2020 Spring Festival
partial-notice forms are review metadata only. Arbitrary partial-amendment
interpretation and automatic protected publication remain unaccepted. Existing independent billing,
qualification, budget, authorization and formal Gate decisions are unchanged.
No live paid call or deployment is asserted. See EC #235 and devflow #1276/#1281.

### 2026-11-04 #81 no-charge runtime and external benchmark status — integrated

- PR #163 (`04df8aa`) connects exact current no-charge candidates to existing
  Operation, DevFarm, Host dispatch, Planner, and Reviewer candidate paths,
  prioritizes them before the existing 128-row bound, and loads reviewed model
  evidence by default in Operation composition. It does not add a second
  scheduler or router.
- PR #166 (`07004e4`) removes Cloudflare's account-wide billing wildcard and
  uses exact reviewed Workers Free model identities. Unknown/future model IDs
  cannot inherit no-charge status. The eight model IDs that the current
  Cloudflare pricing page marks as requiring a paid billing method remain
  denied. DevFarm also requires current exact text-capability evidence before
  retaining an unqualified remote proposal candidate.
- The current configured pool contains 76 unique exact no-charge remote model
  identities: Cloudflare (29), Gemini (4), Mistral (27), OpenRouter (13), and
  Vercel (3). Actual execution still depends on each configured credential,
  provider availability, and that route's current no-charge allowance.
- The existing OpenRouter Benchmarks adapter refreshed external Artificial
  Analysis observations: 101 rows / 38 current, including 19 current coding
  or planning task-fit rows. Nine of the 76 identities have exact score aliases;
  the other 67 remain lower-confidence bounded L1 proposals rather than being
  excluded for missing benchmark scores. Benchmark scores are quality inputs,
  not billing/capability/qualification authority.
- One bounded OpenRouter `:free` request completed through the existing
  Operation route: `nvidia/nemotron-3-ultra-550b-a55b:free`, one Provider call,
  zero cost, no fallback, and no reconciliation requirement. Sanitized evidence
  is [`free-provider-operation-smoke-20261104.json`](../spec/v2/evidence/free-provider-operation-smoke-20261104.json).
  This proves that exact L1 route only, not Worker Host Verification or Phase 8.
- PR #166 exact head passed 68 focused affected tests, `v2-core` for Python
  3.10 and 3.11, and `v2-provider-smoke`; architecture, semantic coherence, and
  compile passed in the Python 3.11 job. Formal L2 supply remains 0 and
  `spec/v2/GATE_STATUS.json` / Phase 8 are unchanged.
- Vercel Ling remains `billing_mode=unknown` because its live model listing
  conflicts with the dated billing notice. It remains non-dispatchable until
  exact no-charge evidence is unambiguous.

### 2026-11-02 README evidence-boundary synchronization

- `2181d2c` updates the v2 README so historical Gemini/Cloudflare/OpenRouter/Ollama qualification artifacts are not described as permanently current. It points operators to the read-only expiry preflight and preserves the separation between model-list, qualification, billing, quota, health, runtime-admission, and Formal Gate evidence.
- This is a documentation-only projection over functional baseline `7d91e3c`; it changes no Provider call, credential, billing, quota, routing, Gate, or Worker acceptance state. The exact-head local `tests/v2` result remains `2213 passed, 1 skipped` from the current clean tree. Exact-head CI for the synchronized `35a9f5f` ref passed v2-core in run `41397855057` and provider-smoke in run `41397855059`; the expiry preflight warning remains an intentional non-blocking stale-evidence signal, not a test failure.

### 2026-11-02 Node 24 Actions migration and evidence-window policy

- Commit `537972c` moves all maintained first-party workflow actions on
  `v2/bootstrap` to the current Node 24-compatible major lines:
  `actions/checkout@v7`, `actions/setup-python@v7`, and
  `actions/upload-artifact@v7`. The workflows remain on GitHub-hosted
  `ubuntu-latest`; no self-hosted runner, credential, or permission boundary
  changed. Exact-head `v2-core` run [41357786227](https://github.com/kinoko34077/dev_agent/actions/runs/41357786227)
  passed both Python 3.10 and 3.11 jobs, and `v2-provider-smoke` run
  [41357786283](https://github.com/kinoko34077/dev_agent/actions/runs/41357786283)
  passed. The workflow steps verified the exact checkout at this commit.
- Future model-list discovery and benchmark candidate observations now use a
  30-day default TTL with a hard 31-day validation ceiling. This is a freshness
  usability adjustment only: capability, billing, quota, health, qualification,
  runtime admission, and Gate evidence remain independent and are not renewed
  by a catalog or benchmark refresh. The prior 7-day snapshots were not
  extended or rewritten.
- Read-only `check_evidence_expiry.py --preflight --horizon-hours 48` at
  `2026-11-01T22:32:38Z` still fails closed: catalog `0/1385`, capability
  `0/500`, benchmark `0/87`, and billing `0/26` are current; qualification is
  `3/13` current now and `0/13` at the horizon. The failures are
  `billing_catalog_no_current_facts`, `no_static_eligible_at_horizon`, and
  `source_exhausted:qualification_matrix`. These are genuine stale-evidence
  observations, not a reason to infer or promote runtime eligibility.
- Focused TTL/expiry/contract tests are `70 passed`; architecture, compile,
  workflow-YAML, and diff checks passed. Formal Phase 8 and protected Gate
  state are unchanged.

### 2026-11-02 #124 DeepSeek direct-billing peak-window guard

- Commit `dd04f24` adds `DeepSeekPricingCalendar`, `DeepSeekPricingGuard`, and
  the `ResourceControlPlane.ensure_selection_allowed()` boundary. The canonical
  `ProviderDispatcher` invokes that boundary immediately before budget/capacity
  reservation, so a direct DeepSeek billable request cannot begin during the
  official weekday peak windows `[01:00,04:00)` and `[06:00,10:00)` UTC.
- Missing or stale official-calendar evidence, an untrusted clock, an unknown
  request-duration bound, and a possible overlap with a peak window fail closed
  with a bounded reason and next-safe wake time. Holiday exemptions are not
  inferred. Existing `free_fixed`/explicit no-charge resources remain governed
  by their own billing authority; this guard does not grant paid admission.
- Focused guard/resource/dispatcher coverage is `12 passed`. Exact-head Core and
  Provider Smoke passed for `dd04f24` in runs `41374453232` and `41374453312`.
  No DeepSeek generation, account-key validation, billing/quota change, or
  runtime qualification was performed. Formal Phase 8 status is unchanged.

### 2026-11-02 Evidence-expiry readout after `dd04f24`

- Read-only `check_evidence_expiry.py --preflight --horizon-hours 48` at
  `2026-11-02T01:50:07Z` reports catalog `0/1385`, capability `0/500`,
  benchmark `0/87`, and billing `0/26` current; qualification is `3/13`
  current now and `0/13` at the horizon, with the next current qualification
  expiry at `2026-11-02T09:29:25Z`.
- The 30-day/31-day policy applies only to future catalog/benchmark candidates;
  no old evidence was extended or rewritten. Local Ollama remains usable only
  through an explicit bounded local-trial path; static runtime eligibility is
  still `0` and no stale evidence is promoted.

### 2026-11-02 #146 Worker JSON repair contract hardening

- Commit `12685be` adds a provider-facing schema for the legacy full-result
  Worker mode. Providers that support structured output now receive the
  durable result fields (`status`, `changed_files`, `tests_run`,
  `tests_passed`, `known_issues`, and `assumptions`) as required, while
  `file_replacements` is bound to the Host-authorized paths. Host validation
  remains authoritative and optional model annotations remain compatibility
  fields.
- A fresh `rework_handoff` now adds a short Host-directed system instruction
  in addition to the sanitized user prompt. It repeats only the exact
  correction responsibility and never forwards raw traceback/provider output.
  Missing full-result fields receive a field-specific `FailureSpec` and
  `RepairDirective`, including safe empty-array defaults where applicable.
- Verification: focused Worker JSON/repair/manifest scope `88 passed`; full
  local `tests/v2` regression `2166 passed, 1 skipped` (Windows ACL
  deployment-owned); `compileall`, architecture, semantic coherence, and
  `git diff --check` passed. Exact-head Core/Provider Smoke CI passed in runs
  `41372075613`/`41372075620`.
- This is an offline contract/prompt hardening slice. It does not add an
  unbounded retry loop, create a new scheduler, claim a real Worker success,
  renew model capability/billing/quota evidence, or change any Phase 8 Gate.
  Evidence: [`devfarm-json-repair-contract-20261102.json`](../spec/v2/evidence/devfarm-json-repair-contract-20261102.json).
- Commit `b1c3c87` adds the direct regression for an omitted `known_issues`
  field: `run_worker` rejects the result, records a `WORKER_OUTPUT_SCHEMA`
  preflight failure, and emits a bounded `FailureSpec`/`RepairDirective` for
  the next authorized rework attempt. The focused scope is now `89 passed`;
  exact-head Core/Provider Smoke passed in runs `41372602828`/`41372602882`.

### 2026-11-02 #146 W0/W1 feasibility and bounded JSON repair contract

- Commit `04a1290` adds the synthetic W0 inventory artifact and integrates
  `assess_worker_feasibility()` into the Worker path before egress/prompt/provider
  dispatch. It measures outbound input size, declared read-context size and
  missing dependencies, rejects malformed acceptance/test contracts, and records
  a non-repairable `FEASIBILITY` pre-dispatch attempt without sending a Provider
  request. Localized output may use a Host-declared `expected_output_chars` budget;
  a missing budget is `reframe_required` rather than a model-format failure.
- Commit `9742c29` binds a Host-selected localized compensation decision to the
  effective output contract, requires/propagates its bounded change budget, and
  includes `MAX CHANGE BUDGET (characters)` in the repair prompt. JSON/schema
  correction remains finite and Host-owned: the model receives only the sanitized
  failure directive, selected contract, exact line-shape/schema, and bounded
  context hints; the Host parses, validates, canonicalizes, creates the patch,
  runs tests, and decides acceptance. No automatic unbounded retry or direct
  model authority over routing/repair is added.
- Verification: W0/W1 focused scope `28 passed`; localized compensation/prompt
  scope `50 passed`; full local `tests/v2` `2161 passed, 1 skipped` (Windows ACL
  deployment-owned); `compileall`, architecture, semantic coherence and diff
  checks passed. Exact-head Core/Provider Smoke for `9742c29` passed in runs
  [41360980365](https://github.com/kinoko34077/dev_agent/actions/runs/41360980365)
  and [41360980242](https://github.com/kinoko34077/dev_agent/actions/runs/41360980242).
- The latest read-only expiry preflight at `2026-11-02T00:06:58Z` with a
  48-hour horizon reports catalog `0/1385`, capability `0/500`, benchmark
  `0/87`, and billing `0/26` current; qualification is `3/13` current now
  and `0/13` at the horizon (the next three qualification facts expire by
  `2026-11-02T09:29:25Z`). New discovery/benchmark candidates use a 30-day
  default and 31-day hard cap, but the older 7-day snapshots were not
  extended. The failures are `billing_catalog_no_current_facts`,
  `billing_catalog_no_current_facts_at_horizon`, `no_static_eligible_at_horizon`,
  and `source_exhausted:qualification_matrix`; no expired billing,
  qualification, capability, benchmark or catalog fact is treated as runtime
  admission, and no evidence was silently renewed.

### 2026-11-02 #146 fresh Worker correction observation and JSON envelope hardening

- A fresh approved local Ollama attempt used `gemma4:12b` through the exact
  binding `ollama:local:gemma4-12b` at `v2/bootstrap@48d07f9`. The one bounded
  attempt completed with zero cost but was deterministically rejected before
  Host Verification because `localized_edit.expected_lines` did not match the
  pinned base revision. No patch, source change, external effect, or
  integration occurred. The immutable result is retained under
  `.devfarm/results/issue146-json-envelope-gemma-20261102/` and the Host
  emitted a bounded directive to re-read the pinned lines without moving the
  requested range.
- Commit `fba3aa7` makes the Worker prompt explicitly require one JSON value
  with no Markdown fence, prose, trailing characters, or second JSON value in
  localized, minimal, and full-result modes. This is an instruction-quality
  hardening only; parsing, schema validation, Host anchor checks, patch
  materialization, tests, review, and integration remain Host-owned.
- Focused correction/prompt/output/preflight/production scope is `52 passed`;
  full local `tests/v2` is `2162 passed, 1 skipped` (Windows ACL
  deployment-owned). Exact-head CI passed in
  [v2-core run 41364860406](https://github.com/kinoko34077/dev_agent/actions/runs/41364860406)
  and [v2-provider-smoke run 41364860447](https://github.com/kinoko34077/dev_agent/actions/runs/41364860447).
- The low-level one-shot Commander plan had `max_attempts=1`, so the failure
  terminalized as `REJECTED/proposal_failed`. The existing Production
  Composition path can perform one bounded `rework_handoff → reassign →
  advance` for `WORKER_OUTPUT_*` failures, then optionally use a distinct
  configured fallback after recurrence; it does not blind-retry provider,
  transport, UNKNOWN, or reconciliation failures. This observation is fresh
  Worker failure/repair evidence, not useful-work acceptance or Phase 8
  promotion.

### 2026-11-02 #146 W2 minimal-replacement A/B observation

- One fresh no-charge Qwen attempt used `ollama:local:qwen3.5-9b` / `qwen3.5:9b`
  with the explicit `minimal_file_replacement` contract against
  `tests/v2/test_devfarm_candidate_selection.py` at base `331b483`. Attempt
  `669b6e117fa444bbaac43b876639a9c2` consumed 3,185 prompt and 404 completion
  tokens at cost `0`.
- The Host rejected the proposal before Host Verification because a
  replacement line contained an embedded LF/CR:
  `WORKER_OUTPUT_LINE_SHAPE`. No patch, test, review, or integration occurred;
  the immutable result remains under
  `.devfarm/results/issue146-w2-minimal-selection-test-qwen-20261102/` and
  Issue #146 records the evidence. This is a format-contract failure, not
  useful-work success. It is the fifth fresh bounded attempt in this cohort;
  no blind retry was dispatched.
- The read-only expiry preflight at `2026-11-02T00:23:33Z` with a 48-hour
  horizon reports canonical catalog `0/1385`, capability `0/500`, benchmark
  `0/87`, billing `0/26`, and qualification `3/13` current now but `0/13` at
  the horizon. The next current qualification expiry is
  `2026-11-02T09:29:25Z`. Failures are
  `billing_catalog_no_current_facts`,
  `billing_catalog_no_current_facts_at_horizon`,
  `no_static_eligible_at_horizon`, and
  `source_exhausted:qualification_matrix`. The 30-day/31-day policy applies
  only to future model-list and benchmark candidates; it does not extend old
  snapshots or shorten qualification/billing evidence. No expired fact was
  renewed and runtime admission remains closed.
- Docs-only synchronization commit `ed84667` passed exact-head `v2-core`
  (`41367048712`) and `v2-provider-smoke` (`41367048940`) CI; both workflows
  checked out the pushed `ed84667` revision.

### 2026-11-02 #146 W3 Host line-array compensation

- Commit `9399755` makes the existing Host-side `line_array_embedded_newline_split`
  normalization reachable for `minimal_file_replacement`; it only splits explicit
  CR/LF transport fragments and leaves exact-base, scope, secret, NUL, size,
  no-op, and independent verification checks unchanged. The Worker prompt now
  describes the normal one-line-per-item contract and this bounded fallback.
- Focused scope passed `60` tests; the full `tests/v2` regression passed `2162`
  tests with one Windows ACL deployment-owned skip. Architecture, semantic
  coherence, compile, and diff checks passed. Exact-head docs-synchronized
  `1fd23ca` passed v2-core `41369830678` and provider-smoke `41369830677`.
- The five historical fresh Qwen/Gemma failures remain immutable evidence
  (`accepted=0/5`, four `FORMAT_PATCH`, one `FEASIBILITY`, cost `0`). This change
  permits one materially different bounded W2 remeasurement when current task
  ownership and no-cost local binding are revalidated; it does not retroactively
  convert those failures into Worker success or routing evidence. Artifact:
  [`weak-model-compensation-w3-linearray-normalization-20261102.json`](../spec/v2/evidence/weak-model-compensation-w3-linearray-normalization-20261102.json).

### 2026-11-02 #146 W2/W3 explicit repair-lineage comparison

- Commit `3b5b501` adds a read-only `compare_devfarm_baseline` CLI and an
  explicit Host-provided `comparison_key`. A repair selection may point at its
  actual rework manifest while retaining the original logical task identity;
  the comparison still requires the same source revision and task class. If no
  key is supplied, the prior strict task-fingerprint matching remains in force.
- The fresh Qwen initial attempt (`5b658b...`) and its one bounded
  `format_repair` attempt (`b292c...`) are now paired without rewriting either
  immutable result. Both produced invalid JSON before Host Verification and
  were not adopted (`accepted=0/1` in each cohort, cost `0`). Repair reduced
  completion tokens and elapsed time but increased prompt tokens; the bounded
  measured conclusion is `neutral`, not a useful-work improvement.
- Evidence: [`weak-model-compensation-w3-initial-20261102.json`](../spec/v2/evidence/weak-model-compensation-w3-initial-20261102.json),
  [`weak-model-compensation-w3-repair-20261102.json`](../spec/v2/evidence/weak-model-compensation-w3-repair-20261102.json),
  and [`weak-model-compensation-w3-comparison-20261102.json`](../spec/v2/evidence/weak-model-compensation-w3-comparison-20261102.json).
  Focused comparison/report coverage is `21 passed`; related Worker/adapter/
  localized regressions are `81 passed`. Exact-head CI for `3b5b501` is still
  pending; no Provider admission, routing promotion, or Gate state changed.

### 2026-11-02 #146 W4 observed candidate screening

- Commit `0134259` adds a read-only candidate report CLI. It accepts only an
  explicit bounded selection, checks every artifact under `.devfarm/results/`,
  binds each candidate to the common logical task/source revision, and reuses
  the existing parser → applicability → deterministic tests → Host → review /
  integration selector. It does not dispatch Providers, mutate plans, apply
  patches, or grant integration authority.
- The fresh W3 initial and bounded format-repair attempts are recorded as two
  distinct candidate artifacts with different attempt/prompt/context
  identities. Both failed at `parser_schema` with
  `WORKER_OUTPUT_INVALID_JSON`; the selector consumed resource units `2`,
  accepted no candidate, and reported one correlated failure signature. This
  is a bounded failure/selection observation, not a candidate-count success or
  useful-work acceptance.
- Evidence: [`weak-model-compensation-w4-selection-20261102.json`](../spec/v2/evidence/weak-model-compensation-w4-selection-20261102.json)
  and [`weak-model-compensation-w4-observed-20261102.json`](../spec/v2/evidence/weak-model-compensation-w4-observed-20261102.json).
  Candidate/route regression coverage is `19 passed`; exact-head CI for
  `0134259` is pending. W5 correction responsibility remains Host-owned and
  allowlisted; W6 comparison remains measurement-only until an accepted
  useful result exists.

### 2026-11-02 #146 W5 correction responsibility evidence

- Commit `80ae857` records the first observed W5 failure/repair lineage and
  the deterministic correction-responsibility policy. The fresh Qwen initial
  attempt `5b658b...` failed with `FORMAT_PATCH`; its one bounded same-task
  repair `b292c...` was dispatched with a fresh identity and also failed
  `WORKER_OUTPUT_INVALID_JSON`. Both remain immutable and unaccepted; the
  repair is not counted as useful-work improvement.
- The offline failure-class matrix maps `FORMAT_PATCH` to Host normalization
  or same-L1 repair, `SEMANTIC_TEST` to an L1 critic, `PROVIDER_TRANSPORT` to
  a bounded alternate L1, and `UNKNOWN_EXTERNAL_EFFECT` to reconciliation.
  The matrix reuses the existing finite routing policy and keeps raw
  diagnostics, model-selected routing, and integration authority outside the
  Worker contract. Verification was `35 passed` across candidate selection,
  observed-report validation, correction routing, compensation, and prompt
  regressions.
- Scope is explicitly `observed_failure_plus_offline_policy_regression`: no
  accepted Worker result, causal useful-work gain, Provider qualification,
  routing promotion, or Formal Phase 8 change is claimed. A fresh accepted
  Worker/Host task remains required for W6 and #127 V1/V3/V4 adoption.

### 2026-11-02 #146 W6 historical useful-work evidence boundary

- Commit `fe19ab0` adds the read-only `report_devfarm_useful_work.py` boundary.
  It consumes only an explicit selection of immutable result artifacts, checks
  the aggregate/attempt identity, source revision, Host verification flags,
  durable recording, accepted-result flag, and changed-file scope, then emits
  bounded totals. It never discovers candidates, infers review or integration,
  dispatches a Provider, or changes routing/Gate authority.
- The explicit historical selection references two distinct no-charge Gemma
  Worker artifacts: the #127 R5 documentation slice and the 2026-09 local
  provider slice. Both are independently Host-verified and accepted in their
  own historical records (`host_verified=2`, `result_accepted=2`, total cost
  `0`). The #127 slice is now explicitly bound to PR #134, its independent
  review, and merge commit `07c9dd2`; the report remains `NOT_VERIFIED` because
  the second selection has no equivalent links and the pair still lacks
  downstream-selection, restart, and fresh-runtime evidence.
- This preserves useful historical work without retroactively satisfying W6 or
  #127 V1/V3/V4. Evidence is in
  [`weak-model-compensation-w6-historical-selection-20261102.json`](../spec/v2/evidence/weak-model-compensation-w6-historical-selection-20261102.json)
  and
  [`weak-model-compensation-w6-historical-observed-20261102.json`](../spec/v2/evidence/weak-model-compensation-w6-historical-observed-20261102.json).
- Verification for the report slice is `52 passed`; the complete local
  `tests/v2` regression at `0a82adc` is `2192 passed, 1 skipped` (the single
  skip is deployment-owned Windows ACL). Exact-head Core 3.10/3.11 and
  Provider Smoke passed in runs `41389809859` and `41389809963`.

### 2026-11-02 latest read-only evidence-expiry preflight

- `python scripts/check_evidence_expiry.py --preflight --horizon-hours 48`
  at `2026-11-02T06:34:48Z` remains fail-closed for static model evidence:
  catalog `0/1385`, capability `0/500`, benchmark `0/87`, billing `27/27`
  current now and at the 48-hour horizon, and qualification `3/13` current
  now but `0/13` at the horizon. The next current qualification expiry is
  `2026-11-02T09:29:25Z`.
- Remaining failures are `no_static_eligible_at_horizon` and
  `source_exhausted:qualification_matrix`. The new non-expiring classification
  applies only to explicit code-owned `fake`/local `ollama` `free_fixed` profiles
  with zero cost and no quota requirement; remote billing facts remain
  time-bounded. The 30-day discovery/benchmark defaults with a 31-day hard cap
  apply only to future candidates; no stale model, qualification, capability,
  quota, health, runtime-admission, or Gate fact was extended or promoted.

### 2026-11-02 provider-quality advisory and local billing-expiry boundary

- Commit `7d91e3c` keeps exact configured Provider/model candidates visible as
  bounded `ProviderCandidateAdvisory` records when quality or qualification
  evidence is missing, but only proposal-only text requests may use the
  non-blocking `QUALIFICATION_UNVERIFIED` advisory. Identity discovery,
  current no-charge billing, text capability, quota, privacy, health, and
  external dispatch remain hard gates; unsafe advisory candidates stay visible
  with `blocks_dispatch=true` and are not silently substituted.
- The billing catalog now marks only code-owned `fake`/local `ollama` profiles
  that are `free_fixed`, zero-cost, and quota-free as `non_expiring_no_charge`.
  Remote recurring/free-provider facts still have explicit expiry windows and
  are evaluated independently from model catalog, benchmark, capability,
  qualification, quota, health, and runtime admission evidence.
- Verification: current-head `tests/v2` is `2213 passed, 1 skipped` (Windows
  ACL deployment-owned); architecture and semantic-coherence checks pass with
  `gate_impact=UNCHANGED` and `network_calls=false`. Exact-head Core and
  Provider Smoke passed in runs `41395198762` and `41395198792`. This does not
  authorize a fresh Worker dispatch, claim V1–V4 useful-work acceptance, or
  promote Formal Phase 8.

### 2026-11-02 #146 length-terminated Worker JSON repair routing

- Commit `7b2d0f6` preserves the fail-closed Worker contract while using the
  provider-neutral `finish_reason` already recorded in the Host metrics. When
  a response ends with `length`/max-token semantics and cannot be decoded as
  one JSON object, the Host records `WORKER_OUTPUT_TRUNCATED` instead of the
  generic `WORKER_OUTPUT_INVALID_JSON`. The raw response remains outside the
  repair handoff.
- The bounded correction is mode- and scope-aware: an existing-file proposal
  may switch once to the Host-owned localized-edit contract; a truncated
  new-file proposal requires a bounded task reframe/split rather than replaying
  the same oversized response. The repair directive requires a shorter,
  complete object, omits optional metadata/prose, and never accepts partial
  JSON. No provider retry, paid call, routing/admission change, or Gate change
  is introduced by this classification.
- Focused Worker output/preflight/compensation/refinement coverage is `71
  passed`; current-head local `tests/v2` is `2196 passed, 1 skipped` (the
  single skip is deployment-owned Windows ACL). Exact-head Core and Provider
  Smoke passed in runs `41391492558` and `41391492656`. This is correction-path
  evidence only; the fresh W0 cohort and #127/#146 useful-work acceptance remain
  unchanged.

### 2026-11-02 #146 W0 observed baseline report

- Commit `3e37b9f` adds a read-only baseline-report boundary and CLI. The
  selection manifest must name every task/attempt, task class, evidence class,
  and common source revision; missing artifacts, unknown fields, duplicate
  identities, or revision mismatches fail closed. The report projects bounded
  metrics only and does not mutate plans, routing, admission, or Gate state.
- The explicit fresh-runtime selection at base `331b483` contains four
  approved no-charge local Ollama attempts (three Qwen and one Gemma). The
  reproducible report records `accepted=0/4`, `proposal_parsed=0/4`,
  `host_verified=0/4`, and `pre_host_failures=4` (three `FORMAT_PATCH`, one
  `FEASIBILITY`), with total cost `0`. No patch, review, integration, or
  runtime-admission claim is made. The selection and rendered report are
  [`weak-model-compensation-w0-observed-selection-20261102.json`](../spec/v2/evidence/weak-model-compensation-w0-observed-selection-20261102.json)
  and [`weak-model-compensation-w0-observed-20261102.json`](../spec/v2/evidence/weak-model-compensation-w0-observed-20261102.json).
- Focused baseline/report tests pass (`16 passed` at this slice). This is the
  first machine-readable W0 observed denominator; it does not establish W6
  useful-work improvement or renew model capability, benchmark, billing,
  quota, health, runtime admission, or Formal Phase 8 evidence.

### 2026-11-02 #146 W1 feasibility projection and Worker generation controls

- Commit `35ec071` binds Host-created local Ollama Worker requests to a
  bounded `temperature=0` generation control. The Ollama adapter accepts only
  that allowlisted control and the range `0..2`; unknown controls and invalid
  values fail closed as `provider_context`. This changes request determinism,
  not Provider qualification, billing, retry, routing, or acceptance authority.
- Commit `7c5b5e9` retains allowlisted W1 facts in each baseline observation:
  feasibility status, input/context bytes, output capacity, and bounded reason
  codes. The four-attempt fresh cohort is unchanged (`accepted=0/4`,
  `proposal_parsed=0/4`, `host_verified=0/4`, `pre_host_failures=4`, cost
  `0`); its one pre-provider feasibility block is now explicit:
  `invalid_acceptance`, input `221838` bytes, context `331067` bytes, output
  capacity `16384` chars, reasons `test_commands_missing` and
  `input_file_too_large`.
- Focused baseline/report and generation-control tests pass; this remains
  non-Gate measurement/contract evidence. No real-model improvement, routing
  promotion, or Phase 8 acceptance is claimed.

### 2026-11-01 #127 CONT-V0 evidence boundary and metrics hardening

- PR #135 (`f2c0e90b`) adds [`02-v0-evidence-boundary-map.md`](requirements/continuity/02-v0-evidence-boundary-map.md), based on the live `v2/bootstrap` head and the GPT共有用 Drive source principles. It records the actual Commander/DevFarm/Supervisor, Worker metrics, advisory routing, ResourceRouter, Operation/Queue/Wait-Wake/Recovery, R0–R5, and Formal Phase 8 boundaries with evidence class, missing seam, owner, and first executable next action.
- The live `.devfarm/metrics.sqlite3` was opened read-only and contained 55 host-verified observations. A reproducible `TypeError` occurred when nullable and string `intelligence_tier` values were mixed in `WorkerMetricsStore.summarize(task_type="worker")`; the focused regression reproduces the old failure and the fix normalizes only the sort key. Returned evidence retains the original `None`/`L1` value.
- Verification: focused metrics/routing `12 passed`; local full `tests/v2` `2072 passed, 1 skipped` (Windows ACL deployment-owned); exact post-merge `v2-core` run [41279162247](https://github.com/kinoko34077/dev_agent/actions/runs/41279162247) and `v2-provider-smoke` run [41279162266](https://github.com/kinoko34077/dev_agent/actions/runs/41279162266) succeeded.
- This is V0/non-Gate evidence only. V1 learned subsequent routing choice, V2 mixed-workload continuity, V3 weak-model adaptation, V4 long-term continuation, and Formal Phase 8 remain unaccepted. No Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred.

### 2026-11-01 #127 CONT-V1 offline evidence transition

- PR #137 (`f31a8a8`) adds `test_evidence_policy_consumes_new_accepted_observations_and_changes_preference` in `tests/v2/test_evidence_routing.py`. It uses an offline `WorkerMetricsStore` with two established accepted observations and a distinct accepted `ollama` observation; after the new observation, `EvidenceBasedRoutingPolicy.preferred_bindings()` changes the advisory order while preserving the existing hard-filtered candidate set.
- Verification: local full `tests/v2` `2073 passed, 1 skipped` (deployment-owned Windows ACL); post-merge exact-head Core run [41280336657](https://github.com/kinoko34077/dev_agent/actions/runs/41280336657) and Provider Smoke run [41280336689](https://github.com/kinoko34077/dev_agent/actions/runs/41280336689) both succeeded.
- This is an offline/synthetic contract test, not a real-model V1 acceptance. No Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred. Real V1 requires a newly authorized bounded Worker/Host task and independent task-outcome evidence; the current Devflow read is `coverage_status=INCOMPLETE` and `can_authorize_execution=false`, so the protected Commander state was not changed.

### 2026-11-01 #127 CONT-V2 offline restart continuity

- PR #139 adds `test_runtime_coordinator_restart_keeps_mixed_wait_parked_without_replaying_ready_work` in `tests/v2/test_operation_runtime.py`. It parks an uncertain `WAITING_RECONCILIATION` task across a RuntimeCoordinator restart while an independent deterministic task remains completed exactly once; no external effect is replayed.
- Verification: focused/related tests `33 passed`; local full `tests/v2` `2074 passed, 1 skipped` (deployment-owned Windows ACL). PR-head exact CI for reviewed `3ff5be97` passed kernel 3.10/3.11 in run [41282962531](https://github.com/kinoko34077/dev_agent/actions/runs/41282962531) and Provider Smoke in run [41282962517](https://github.com/kinoko34077/dev_agent/actions/runs/41282962517); accepted merge is `3f0d5bd1`.
- This is offline/synthetic V2 evidence, not a real Provider/Worker mixed workload, quota wake, or Formal Phase 8 acceptance. No Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred. Real V2 remains dependent on a newly authorized bounded Worker/Host task and independent external-effect evidence.

### 2026-11-01 accepted head / projection hardening

- The remote `v2/bootstrap` advanced to `af5d54c0` after Discord protected-scope selection hardening and PR #143's semantic projection-path fix. The latter keeps docs-only Current State/evidence-map synchronization from producing a false `sync_required` result; it does not change Gate authority or runtime admission.
- Verification for PR #143 exact reviewed head `7c88cf9`: full local `tests/v2` `2075 passed, 1 skipped`; semantic coherence `projection_only=true`, `sync_required=false`, `gate_impact=UNCHANGED`, `network_calls=false`; kernel 3.10/3.11 and Provider Smoke CI passed.

### 2026-11-01 #127 V3/V4 offline evidence-boundary hardening

- Commit `c1e2b3b` makes Worker-metric replay identity durable: exact replays remain idempotent, while a changed model/binding/result/usage/test payload for the same `(task_id, request_id)` is rejected instead of replacing the accepted observation.
- `EvidenceBasedRoutingPolicy` now validates numeric and timestamp fields for every returned summary, including summaries outside the caller's hard-filtered candidate set; malformed non-candidate data fails closed rather than being silently discarded.
- Verification: focused continuity/metrics/evidence/adaptation suite `136 passed`; full local `tests/v2` `2087 passed, 1 skipped`; compileall and diff check passed; semantic coherence with model funnel passed with `network_calls=false` and `gate_impact=UNCHANGED`. Exact-head Core/Provider Smoke CI runs `41295744540`/`41295744489` passed.
- This remains deterministic/offline hardening only. No real Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred. Real V1 learned-choice, real-provider V2 mixed continuity, V3/V4 live continuity, and Formal Phase 8 remain unaccepted.

### 2026-11-01 #127 V4 offline continuity composition

- Commit `ef53021` adds `test_offline_v4_two_units_feed_next_choice_and_resume_after_interrupt`. It runs two distinct bounded Operation tasks, records one accepted host-observed Worker result, uses the existing evidence policy to choose the next exact candidate without expanding the hard-filtered set, then parks the second task at a durable user-delay interruption and completes it once after a RuntimeCoordinator restart.
- Verification: focused V4/metrics/runtime/adaptation suite `144 passed`; full local `tests/v2` `2088 passed, 1 skipped`; exact-head Core/Provider Smoke CI passed.
- This is a deterministic/offline composition proof only. It does not demonstrate a real Provider/Worker loop, Claim/Lease, sustained autonomous operation, or Formal Phase 8.
- This is structural/offline evidence only. No Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred. Formal Phase 8 and real-model continuity claims remain unchanged.

### 2026-11-01 #127 Worker evidence correlation hardening

- Commit `c47b43b` extends the development-only `WorkerMetricsStore` schema to v2 with optional `attempt_id`, `verification_id`, and `source_revision` fields. Existing `task_id + request_id` identity remains authoritative; a changed correlation payload is rejected as a conflicting replay rather than overwriting the accepted observation.
- The v1→v2 migration adds the columns transactionally and preserves legacy rows with null correlation fields. Read-only opening validates the exact current schema and required columns; no live `.devfarm` database was migrated during this slice.
- Verification: metrics/migration focused tests `8 passed`; related metrics/evidence/resource/V4 tests `30 passed`; full local `tests/v2` and exact-head CI remain green. This improves future evidence lineage but does not retroactively complete correlation for the 55 existing observations.
- This is deterministic/offline DevFarm observability hardening only. No Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred; V1 real useful-work feedback, V2 real mixed continuity, V3/V4 live acceptance, and Formal Phase 8 remain unaccepted.

### 2026-11-01 #127 legacy metrics read-only compatibility

- Commit `acabfc9` allows `WorkerMetricsStore.open_read_only()` to inspect schema v1 databases without migration or writes. New correlation fields are projected as `null`; write access still follows the explicit v1→v2 migration path.
- The repository `.devfarm/metrics.sqlite3` was opened via SQLite `mode=ro` and re-summarized: 55 records remained readable, with no file/state mutation. Regression coverage includes v1 read-only list/summarize plus the full v2 metrics migration path.
- Verification: focused metrics/evidence/resource tests `30 passed`; full local `tests/v2` `2091 passed, 1 skipped`; exact-head Core [41298803547](https://github.com/kinoko34077/dev_agent/actions/runs/41298803547) and Provider Smoke [41298803552](https://github.com/kinoko34077/dev_agent/actions/runs/41298803552) succeeded.
- This is non-Gate compatibility evidence only. No live database migration, Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred.

### 2026-11-01 #127 Host Verification correlation binding

- Commit `407d5d4` moves the development-only metrics write in `apply_and_verify()` until after the append-only Host Verification record is written and its `verification_id` is assigned. This prevents a normal accepted Host result from being persisted with a null verification correlation.
- Regression coverage proves that the returned `verification_id` and the read-only metrics row refer to the same attempt and exact verification artifact. The prior ordering was reproduced as a failing test (`NULL` metrics ID versus the written verification ID) before the fix.
- Focused metrics/patch/resource tests `65 passed`; full local `tests/v2` `2092 passed, 1 skipped` (deployment-owned Windows ACL); exact-head Core 3.10/3.11 [41300018542](https://github.com/kinoko34077/dev_agent/actions/runs/41300018542) and Provider Smoke [41300018546](https://github.com/kinoko34077/dev_agent/actions/runs/41300018546) succeeded. This remains deterministic/offline observability hardening only; no Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred.

### 2026-11-01 #127 metrics migration crash rollback

- Test commit `529f1f2` injects an exception after the first v1→v2 `ALTER TABLE` and verifies SQLite rollback leaves schema marker `1`, no partial correlation column, and a readable legacy read-only store. This is a regression proof for the existing explicit migration path; it does not migrate the live `.devfarm` database.
- Focused migration/read-only tests `3 passed`; full local `tests/v2` `2093 passed, 1 skipped` (deployment-owned Windows ACL); exact-head Core [41300986510](https://github.com/kinoko34077/dev_agent/actions/runs/41300986510) and Provider Smoke [41300986561](https://github.com/kinoko34077/dev_agent/actions/runs/41300986561) succeeded. This remains deterministic/offline observability hardening only; no Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred.

### 2026-11-01 #127 semantic projection path correction

- Commit `c042603` adds `docs/DEVFARM.md` to the existing bounded state-projection allowlist and pins the omission with a semantic-coherence regression. Before the fix, the current docs-only runbook synchronization correctly changed no Gate or runtime authority but was reported as `sync_required=true`; after the fix, the current HEAD reports `projection_only=true`, `sync_required=false`, `gate_impact=UNCHANGED`, and `network_calls=false`.
- Semantic test file: **16 passed**; full local `tests/v2`: **2093 passed, 1 skipped** (deployment-owned Windows ACL); exact-head Core [41302235820](https://github.com/kinoko34077/dev_agent/actions/runs/41302235820) and Provider Smoke [41302235795](https://github.com/kinoko34077/dev_agent/actions/runs/41302235795) succeeded. This remains diagnostic/documentation-boundary hardening only; formal Gate values and real-model acceptance are unchanged.

### 2026-11-01 #127 exact replay freshness hardening

- Commit `06913dd` makes an exact `(task_id, request_id)` Worker-metric replay fully idempotent: the accepted row is returned unchanged and its original `recorded_at` is preserved. A replay with a later timestamp can no longer extend freshness/expiry without a new Host-verified observation.
- The focused regression first reproduced the old behavior (the second replay changed `recorded_at`) and now asserts that both the returned record and SQLite row retain the first timestamp. Related metrics/evidence tests: **11 passed**; full local `tests/v2`: **2093 passed, 1 skipped** (deployment-owned Windows ACL).
- Exact-head Core run [41304247208](https://github.com/kinoko34077/dev_agent/actions/runs/41304247208) and Provider Smoke run [41304247228](https://github.com/kinoko34077/dev_agent/actions/runs/41304247228) succeeded. This is deterministic/offline evidence hardening only; no Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred.

### 2026-11-01 #127 concurrent replay serialization

- Commit `f45a1f9` closes the cross-connection race in `WorkerMetricsStore.record()`: identity comparison and the write now share a SQLite `BEGIN IMMEDIATE` transaction. A second `WorkerMetricsStore` connected to the same database cannot pass the preflight check concurrently and overwrite a different payload for the same `(task_id, request_id)`.
- The new regression deliberately synchronizes two separate connections after the old non-atomic preflight. It is RED on the prior implementation (both conflicting writes were accepted) and GREEN after the fix (one exact observation is accepted and the conflicting replay is rejected; the accepted row remains unchanged).
- Focused metrics suite: **12 passed**; full local `tests/v2`: **2094 passed, 1 skipped** (deployment-owned Windows ACL). Architecture, semantic coherence, compileall, and diff checks passed. Exact-head Core [41306057328](https://github.com/kinoko34077/dev_agent/actions/runs/41306057328) and Provider Smoke [41306057357](https://github.com/kinoko34077/dev_agent/actions/runs/41306057357) both concluded successfully.
- This is deterministic/offline observability hardening only. No Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred. Real V1 learned-choice, real-provider V2 mixed continuity, V3/V4 live continuity, and Formal Phase 8 remain unaccepted.

### 2026-11-01 #127 concurrent replay regression stabilization

- Commit `03005ee` revises the cross-connection replay test so it synchronizes only the worker start, then observes the actual database behavior. It explicitly records any identity `SELECT` performed outside a transaction and requires none; it also accepts whichever single payload wins the serialized race instead of assuming the `verified=True` worker wins.
- The focused concurrency test passed 20 consecutive runs. A controlled mutation removing `BEGIN IMMEDIATE` produced the expected RED result (both workers reached identity selection outside a transaction), then the production transaction boundary was restored. The full local `tests/v2` suite remains `2094 passed, 1 skipped`.
- Exact-head Core run [41308991740](https://github.com/kinoko34077/dev_agent/actions/runs/41308991740) and Provider Smoke run [41308991759](https://github.com/kinoko34077/dev_agent/actions/runs/41308991759) both concluded successfully. This remains deterministic/offline observability hardening only; no Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred.

### 2026-11-01 #127 concurrent exact replay idempotence

- Commit `53eb99d` adds a separate two-connection regression for an exact same-payload replay. Both calls must succeed, both returned records must expose one unchanged `recorded_at`, and the database must retain exactly one observation; the test does not assume which connection acquires the write lock first.
- The focused same-payload concurrency test passed 20 consecutive runs. The broader local `tests/v2` suite is `2095 passed, 1 skipped` (deployment-owned Windows ACL); the prior mutation evidence for the transaction boundary remains recorded above.
- This is deterministic/offline observability hardening only. No Provider generation, paid call, credential/permission/Gate change, release/deploy, or UNKNOWN replay occurred.

### 2026-11-02 #81 read-only model catalog refresh (candidate only)

- The current discovery manifest contains 15 configured bindings across 10 Providers. Existing `ProviderModelDiscovery` performed only official model-list `GET` requests through the Host process boundary; no generation, billing, credential, or permission mutation was attempted.
- Candidate [`model-catalog-refresh-20261102.json`](../spec/v2/evidence/model-catalog-refresh-20261102.json) records 1,442 model-list entries from 13 successful bindings: Cloudflare 73; Gemini `core`, `worker`, and `free-2` through `free-5` 60 each; Mistral 55; local Ollama 8; Ollama Cloud 25; OpenRouter 416; SambaNova 7; Vercel 498.
- Failed bindings remain explicit: DeepSeek `deepseek:account` (`ValueError` from absent configured credential; no request was sent) and Groq `groq:account` (official list request failed with sanitized `HTTPError`; no response body or secret was persisted). No old catalog rows were renewed or guessed into the candidate, and the canonical catalog, alias/capability/benchmark, billing, quota, health, runtime admission, and Phase 8 Gate remain unchanged.
- Candidate integrity validation passed: manifest coverage 15 = refreshed 13 + failed 2, no duplicate identities, failed-binding rows remain absent/unchanged, no credential/header material, and no canonical/Gate diff. Focused catalog/evidence tests are `72 passed`; current full `tests/v2` is `2095 passed, 1 skipped` (deployment-owned Windows ACL skip). Exact-head CI for the current branch projection remains green at `9b50d16` (Core runs [41311010554](https://github.com/kinoko34077/dev_agent/actions/runs/41311010554) and Provider Smoke [41311010583](https://github.com/kinoko34077/dev_agent/actions/runs/41311010583)).

### 2026-11-02 #81 candidate refresh rerun with current evidence window

- Candidate [`model-catalog-refresh-20261102-rerun.json`](../spec/v2/evidence/model-catalog-refresh-20261102-rerun.json) repeats the same read-only official model-list GET across all 15 configured bindings. It records 1,442 entries from 13 successful bindings, including all six Gemini bindings (60 models each) and local Ollama (8); observations are `2026-11-02T10:25:22Z`–`10:25:26Z` and expire after the current 30-day catalog window on `2026-12-02`.
- The two failures remain explicit and scoped: DeepSeek `deepseek:account` had no configured credential and sent no request; Groq `groq:account` returned a sanitized `HTTPError`. The candidate has zero duplicate identities and no secret/header material. This rerun does not overwrite the canonical 1,385-row catalog and does not refresh capability, benchmark, qualification, billing, quota, health, runtime admission, or Formal Gate evidence.
- Focused catalog/diagnostic/expiry checks are `67 passed`; the current full `tests/v2` result at the same branch is `2221 passed, 1 skipped` (deployment-owned Windows ACL). The read-only expiry preflight still correctly reports canonical catalog/capability/benchmark/qualification as `0 current`, billing `27/27 current`, and static eligibility `0`; therefore Gemini remains a safe proposal candidate only when its exact current no-charge profile is independently satisfied, not a runtime/formal route.

### 2026-11-02 #142 Discord scope read-boundary investigation

- Read-only source tracing at `57e6033` followed `DiscordScope.resolve_file/resolve_directory` → `discord/bot.py` binding persistence → `discord/composition.py::_structured_inputs` → durable `Task.inputs` → `runtime/controller.py::_build_model_request` task-context serialization.
- The persisted `discord_scope.directory` / `discord_scope.files` values are currently structured hints only. A repository-wide search found no downstream consumer that opens or reads them, so the requested post-selection link-swap case is not reachable through a current file-reader. This is not an OS-sandbox or future-reader safety claim.
- Evidence and required future boundary were recorded in [Issue #142](https://github.com/kinoko34077/dev_agent/issues/142#issuecomment-6562064612): any future reader must revalidate at read/open time and use descriptor/no-follow controls where feasible. No production Discord state, credentials, `.devfarm`, Gate, or external effect was changed.

### 2026-11-02 #127 bounded local capability probe path (non-Gate)

- Commit `95ef72f` makes the fixed development-only capability probe explicit for local use: callers must provide the configured binding identity and opt into `--allow-local`; the existing Provider/authority boundary remains unchanged. Focused DevFarm tests are `36 passed`.
- A fresh one-request-per-level run against installed `qwen3.5:9b` through `ollama:local:qwen3.5-9b` passed P0–P4 and recorded P5 as `model_output_invalid`; raw model output was not persisted, the model was unloaded after the run, and no retry or escalation was attempted. Exact artifact IDs and the boundary are recorded in Issue #127.
- The same bounded ladder against installed `gemma4:12b` through `ollama:local:gemma4-12b` passed P0–P5. Raw output was not persisted and the model was unloaded after the run; this remains capability-only evidence, not Worker/Host acceptance.
- A fresh read-only `check_evidence_expiry.py --preflight` still reports canonical static eligibility `0` now and at the 48-hour horizon (catalog 0/1,385, capability 0/500, benchmark 0/87, billing 0/26, qualification 3/13 now and 0/13 at horizon); candidate/local observations do not renew those layers.
- Full local `tests/v2` is `2097 passed, 1 skipped`; Architecture, semantic coherence (`gate_impact=UNCHANGED`), compileall, diff checks, and exact-head Core/Provider Smoke CI passed. This is fresh local capability evidence only: it is not Worker/Host Verification, does not satisfy R5, and leaves #127/#65/#11, `GATE_STATUS`, runtime admission, billing/quota/health, Phase 8, release, and deployment unchanged.

### 2026-10-11 #81 Provider evidence freshness / model identity (non-Gate)

- PR #85 (merged `a0f434f1`) repairs the date-dependent **test fixtures** only; production billing/qualification clocks remain real, security tests still reject expired free-tier facts, and exact-head Core/Provider Smoke passed before and after integration (post-merge [Core run 38133833188](https://github.com/kinoko34077/dev_agent/actions/runs/38133833188), [Smoke run 38133833214](https://github.com/kinoko34077/dev_agent/actions/runs/38133833214)); PR #88's separate initial Core failure arose from its machine-label change, not a fixture regression.
- PR #83 (merged `344716d5`) extends existing **offline/read-only** `check_evidence_expiry.py` with exact provider/binding/model reviewed-billing validity, horizon reporting, and explicit all-expired warnings. It **does not** renew a trusted price, create account authority, perform generation, or grant runtime eligibility.
- PR #87 (merged `743e50ec`) makes Gemini decode fail closed when an explicit `modelVersion` differs from the selected exact model or is malformed (including null). The typed, non-retryable `provider_decode` remains reconciliation-required/no-replay, with bounded model-shaped identity diagnostics but no implicit alias or qualification inheritance.
- Gemini configured aliases/actual `modelVersion` identity compatibility was raised for follow-up review on PR #88; alias usability is **not yet established** for any exact formal route and cannot inherit qualification, billing or tier merely by aliasing.
- Source-level expiry remains real: the trusted billing default review window ended 2026-10-09 00:00Z, the reviewed Cloudflare wildcard ended 2026-10-10 00:00Z. The latest stored discovery/capability and benchmark observations also have their own 2026-10-11 expiry windows. Do not move these dates forward without exact source-backed/account-specific review.
- **F1 public pricing review:** [PR #90](https://github.com/kinoko34077/dev_agent/pull/90) merged `54cc88ae`, adding Oct 11 Cloudflare Workers Free public pricing evidence and seven paid-model exclusion regressions. Workers Paid may bill above the Free allocation. **No trusted runtime billing expiry changed** (the Cloudflare wildcard still expired Oct 10), because account tier and overage status were not observed.
- **F3 safe account observation path:** [PR #92](https://github.com/kinoko34077/dev_agent/pull/92) merged `4e59b83f`, adding operator-only Cloudflare subscription GET with existing Billing Read scope, redacted label hints, bounded output and offline security tests. `admission_ready=false` and `trusted_no_charge=false` for every response; this tool does not establish account mode or quota, renew any stale catalog/qualification, or access credentials in CI. Exact-head postmerge [Core 38184396258](https://github.com/kinoko34077/dev_agent/actions/runs/38184396258) and [Smoke 38184396317](https://github.com/kinoko34077/dev_agent/actions/runs/38184396317) succeeded.
- **Formal remote Phase 8 state unchanged:** #65 WO-1 remains `PRECHECK_BLOCKED`; historical formal/independent `RUNTIME_ELIGIBLE` supply = 0 after #76; no fresh exact quota/health/liveness/billing-eligible route has been observed during #81. No root, paid fallback, historical effect replay, or protected Gate promotion.
- **F2 scheduled expiry watch merged, first scheduled run pending:** [PR #91](https://github.com/kinoko34077/dev_agent/pull/91) was owner-authorized and merged normally into default legacy v1 `main@38187950a2101b9c92f4b84ed36c494f34647d36`. Its reviewed single workflow checks out maintained `v2/bootstrap` read-only (no persisted checkout credentials), uses no Provider secrets or pip install, and runs the offline expiry diagnostic warning-only at cron 05:23 UTC / 14:23 JST daily. PR own-workflow and v1 clean-clone CI succeeded; **no actual postmerge scheduled run has yet been verified**. This diagnoses staleness; it does not auto-renew a trusted billing fact, discover/qualify a Provider, enable Phase 8, change default branch settings, or call paid APIs.
- Authorities: [#81](https://github.com/kinoko34077/dev_agent/issues/81) supports diagnosis/remediation; [#64](https://github.com/kinoko34077/dev_agent/issues/64)/[#65](https://github.com/kinoko34077/dev_agent/issues/65) own formal runtime trial; [#11](https://github.com/kinoko34077/dev_agent/issues/11) owns protected acceptance.

### 2026-10-07 #49 required-check Gate reconciliation

- Live GitHub ruleset readback confirms active ruleset `22939885` on `refs/heads/v2/bootstrap` with exact required contexts `kernel (3.10)`, `kernel (3.11)`, and `provider-smoke`; deletion and non-fast-forward updates are also blocked. The explicit Human owner bypass remains present and documented.
- Protected `spec/v2/GATE_STATUS.json` was reconciled through PR #77 / merge `670a05173cc92b87d8dd8a3b50fe3e4d6da78801`; post-merge `v2-core` run `37616050933` and `v2-provider-smoke` run `37616051157` are GREEN.
- This closes repository-settings Issue #49 only. #65 remains `PRECHECK_BLOCKED / WO-1`; `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED`, G6O1, OS sandbox, Provider and deployment boundaries are unchanged.

### 2026-10-05 #76 Stage A–D current frontier

- `85fd34b` records the reviewed refresh of the existing canonical model catalog, alias, capability, and benchmark evidence plus the test-clock correction required by exact-head CI. The refreshed window contains 1,385 current catalog rows, 500 current capability rows, 87 current benchmark rows, and 141 statically eligible candidates; it does not itself grant runtime admission.
- The exact no-charge L2 candidate `gemini:core / gemini-3.8-flash` was selected for one fresh Stage D observation. Strict quota admission failed closed before Provider I/O because quota telemetry was absent. The explicit existing unknown-quota bootstrap path then reached the Provider with fresh request `7f91bde2-d323-4185-8e6c-9fd273185d8d` and returned failover-safe `provider_unavailable` with `reconciliation_required=false`.
- Formal supply remains `0`, independent exact-route supply remains `0`, and `RUNTIME_ELIGIBLE` was not observed. No R9 root was created; no previous UNKNOWN/reconciliation request was replayed; no paid fallback, credential mutation, or Gate mutation occurred. Bounded records: [`model-evidence-refresh-r9-capability-benchmark-20261005.json`](../spec/v2/evidence/model-evidence-refresh-r9-capability-benchmark-20261005.json) and [`r9-stage-d-gemini-core-runtime-observation-20261005.json`](../spec/v2/evidence/r9-stage-d-gemini-core-runtime-observation-20261005.json).
- Exact-head CI for `85fd34b` is green: `v2-core` run `37220734754` (`1888 passed, 12 skipped` on both kernels) and `v2-provider-smoke` run `37220734743`. #65 remains `PRECHECK_BLOCKED / WO-1`. The first unfinished action is a new safe admission/liveness signal followed by a fresh identity; do not retry the recorded request or create a formal R9 root while the current route is unavailable. `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remains unchanged.

### 2026-10-04 #68 canonical execution model checkpoint

- `627a654` introduced the provider-neutral canonical execution vocabulary without adding a second Router, scheduler, state store, or Provider framework. The existing `ModelRequest`/`ModelResponse` remain the canonical request/result types; `ExecutionRequirement`, typed `RouteConstraints`, `FieldPresence` (`UNSPECIFIED` / `VALUE(T)` / `EXPLICIT_NONE`), deterministic requirement digest, typed `UNSUPPORTED_CAPABILITY`, and `EffectiveRouteDecision` now project through the existing ResourceRouter/ResourceControlPlane.
- Formal tier and route checks remain Host-owned and pre-dispatch: the affected tests cover L2 rejection of an L1 resource, L1-compatible local acceptance, bounded billing/quota/privacy/health diagnostics, and no Provider call. Explicit role metadata is propagated only for planner/critic/reviewer paths; ordinary Worker requests preserve the legacy metadata shape and derive the default role from `task_type`.
- The first exact-head CI run exposed that compatibility regression; `0b455f9` fixed it. Final local verification is `1831 passed, 1 skipped`, Architecture `PASS`, Compile `PASS`. Exact-head CI is green: `v2-core` run `37182889000` and `v2-provider-smoke` run `37182888983`.
- The remaining cross-composition/adapter acceptance audit was completed in `ddc8e6e`; no external Provider call, Cloudflare replay, Gemini poll, paid fallback, or Gate mutation was performed. Phase 8 remains `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED`.

### 2026-10-04 #68 acceptance closure and #69 handoff

- `ddc8e6e` adds the final narrow evidence for #68: the Operation-facing ResourceControlPlane and the existing DevFarm `compose_resource_pool` produce identical `EffectiveRouteDecision` data for the same exact route and canonical request; the existing Gemini and Cloudflare adapters normalize their native response envelopes to the same provider-neutral `ModelResponse` semantics while preserving one `ExecutionRequirement` digest and explicit field presence.
- Focused verification for the added acceptance tests: `17 passed`. Exact-head CI for `ddc8e6e` passed `v2-core` on kernels 3.10 and 3.11 (`1822 passed, 12 skipped` each; Architecture and Compile passed on the 3.11 lane) and `v2-provider-smoke` passed. The Discord-related skips are known environment-dependent tests, not new failures.
- #68 acceptance is complete for handoff. The next structural action is #69: unify production intelligence-tier authority. Do not start #70/#71 in parallel until the #69 boundary is accepted; preserve the required order `#69 -> #70 -> #71 -> #72 -> #73 -> fresh #65 -> #11`.
- No Provider call, Cloudflare replay, Gemini polling, paid fallback, credential/permission mutation, protected-Gate edit, release/deploy, or R9 rerun occurred in this slice.

### 2026-10-04 #69 production intelligence-tier authority closure and #70 handoff

- `42afb2d` adds one shared `ProductionTierAuthority`/`ProductionTierDecision` boundary and routes Operation, ResourceRouter, DevFarm resource/worker admission, planner shadow, and repair through it. Remote configuration, persisted labels, and profile metadata cannot promote a route without current exact qualification; model-admission evidence can refine qualification, while conflicting evidence fails closed.
- Local execution retains an explicit conservative L0/L1 policy. Local L2/L3 and remote tier grants require evidence; tier source/provenance is retained in resource metadata and diagnostics. Existing L1 Worker behavior remains covered, and no Provider registry, scheduler, lifecycle, or state store was added.
- Verification: full `tests/v2` `1842 passed, 1 skipped`; Architecture `PASS`; Compile `PASS`; diff secret scan `PASS`. Exact-head CI for `42afb2dda0797e1a27019c3427a4fac407ef77fd` passed `v2-core` kernels 3.10 and 3.11 plus `v2-provider-smoke` (runs `37185944928` and `37185944937`).
- #69 is closed as completed. The next ordered implementation slice is #70: put wait/wake semantics on the canonical execution lifecycle using existing DurableQueue, checkpoint, lease/fencing, `WAITING_DEPENDENCY`, and `wake_at` boundaries. No external Provider retry, Cloudflare reconciliation replay, or Formal Gate change occurred.

### 2026-10-04 #70 typed durable wait/wake closure and #71 handoff

- `ca99549` adds the canonical typed `WaitCondition` contract: wait kind, bounded subject, creation source, single wake authority, satisfiable wake predicate, optional deadline, replay policy, and compatibility queue reason. The registry covers every current deferred `TaskStatus`; malformed/stale typed projections rebind from bounded legacy metadata instead of creating an anonymous wait.
- Controller, Operation, planning, lifecycle, Discord user-delay, and Worker finalization now persist or derive the same wait meaning. Provider saturation remains binding/pool targeted; quota waits retain the observed quota domain; maintenance wake uses the existing RuntimeCoordinator maintenance boundary; and reconciliation remains `NO_EXTERNAL_REPLAY`.
- Verification: focused affected scope `91 passed`; full `tests/v2` `1860 passed, 1 skipped` (the existing Windows ACL deployment-owned skip); Architecture `PASS`; compileall `PASS`; diff check `PASS`; no Provider call, Cloudflare replay, credential mutation, or protected Gate change.
- Exact-head CI for `ca99549` passed `v2-core` run `37188891439` and `v2-provider-smoke` run `37188891442`.
- #70 is ready for closure after the Issue acceptance update. The next ordered slice is #71: collapse Operation and DevFarm onto one canonical execution lifecycle, reusing #68 request/route semantics and this #70 wait/wake vocabulary. Formal `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remains unchanged.

### 2026-10-04 #71 canonical execution identity/lifecycle projection — first slice

- `fed99a5` adds the first bounded #71 foundation without adding a second scheduler, lifecycle store, Provider registry, or authority: `ExecutionLifecycleStage` and immutable `CanonicalExecutionBinding` now provide one provider-neutral vocabulary and stable logical child identity beside the #68 canonical request/route model.
- Operation planning persists the logical child binding; the existing handoff boundary adds the exact DevFarm backend task identity and advances the binding to `HANDED_OFF`. DevFarm Commander plan/manifest candidates carry the same binding, and the production composition boundary validates both projections before execution.
- Accepted stable DevFarm observations (`DISPATCHED`, `PROPOSED`, `HOST_VERIFIED`) project onto the Operation child binding; duplicate observations are idempotent, identity conflicts and lifecycle regressions fail closed, and authoritative integration advances the same binding to `INTEGRATED` before dependency release.
- Verification: focused affected scope `122 passed` after the initial full run exposed and the slice fixed seven composition-boundary regressions; Architecture `PASS`; Compile `PASS`; diff check `PASS`. Exact-head CI for `fed99a5` is green: `v2-core` run `37192126121` and `v2-provider-smoke` run `37192126153`. The kernel 3.10 matrix intentionally skips Architecture/Compile after its green pytest run; kernel 3.11 runs both successfully.
- #71 remains open. The next slice is to make the canonical lifecycle observation path complete across restart/idempotency and derive DevFarm storage/projection from the canonical facts, while preserving Host Verification, Reviewer, Integration, wait/wake, and authority separation. Formal `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` and external Provider/reconciliation status remain unchanged.

### 2026-10-04 #71 canonical lifecycle projection — restart, handoff, and fail-closed consistency

- `3f9a18d`, `faafe67`, and `cf6e719` complete the next bounded #71 implementation slice without introducing a second scheduler, lifecycle store, Provider registry, or authority. Canonical bindings now retain attempt/result/verification/review/integration/dependency facts; Commander/Supervisor restart reconstruction and handoff reuse those facts; duplicate observations remain idempotent; and contradictory Operation/DevFarm stage or authority projections fail closed.
- Dependent continuation is initialized as canonical `WAITING`, and the existing dependency wake boundary resets the attempt when moving it to `READY`; this preserves #70 wait/wake semantics rather than inventing a DevFarm wait state. Integration and `CODE_INTEGRATED` continuation continue to derive from canonical Host-owned integration facts.
- A compatibility regression found by exact-head CI was fixed in `cf6e719`: pre-canonical MCP plans retain their durable supervisor projection, while plans carrying canonical facts reconstruct their next action from canonical state. The same slice makes read-only model diagnostics reproducible with an explicit observation timestamp; it does not extend evidence validity or promote runtime admission.
- Verification: focused repair scope `15 passed`; exact-head `v2-core` run `37197598991` and `v2-provider-smoke` run `37197599023` are PASS. Kernel 3.11 Architecture/Compile passed; kernel 3.10 pytest passed and its non-applicable Architecture/Compile steps were skipped. Formal Gate remains unchanged; Cloudflare reconciliation request remains no-replay and Gemini/remote liveness remains evidence-only.
- #71 implementation acceptance is ready for the owning Issue update. The #72 bounded model-evidence/qualification supply funnel is accepted at `7bdeaa1`; it is a read-only diagnostic projection and does not grant routing authority. The next ordered slice is #73: semantic coherence, anti-duplication, and generated-state checks. Do not start fresh #65 R9 or #11 activation until #73 is accepted and a fresh route/admission signal exists.

### 2026-10-04 #72 bounded model-evidence and qualification funnel

- `7bdeaa1` adds one read-only `model_funnel` projection over the existing exact discovery catalog, alias catalog, benchmark catalog, capability catalog, high-confidence qualification resolver, billing profile boundary, and explicit runtime admission snapshot. It reports current/expired discovery, independent evidence-layer coverage, role/tier grouping, qualification state, runtime observation state, bounded refresh need, and exact provider+binding route counts.
- The existing diagnostic CLI now exposes the funnel through `--summary --json`. Candidate selection is bounded and deterministic; no Provider call, live qualification, billing/quota inference, route promotion, new state store, scheduler, or Provider framework was added. `RUNTIME_BOOTSTRAP_ADMITTED` is explicitly not formal supply; formal supply requires current exact evidence, current explicit billing profile, high-confidence qualification, and `RUNTIME_ELIGIBLE`.
- Verification: focused model-evidence/admission scope `62 passed`; local Architecture `ARCHITECTURE_PASS`; compileall and diff/secret checks passed. Exact-head `v2-core` run `37199133934` and `v2-provider-smoke` run `37199133908` passed; the 3.10 Architecture/Compile steps are workflow-skipped by matrix design and the 3.11 steps passed.
- Global judgment: #72 closes the evidence-visibility gap but does not manufacture independent L2 supply. The next ordered action is #73 anti-duplication/semantic coherence checks, then a fresh #65 R9 only after a route is genuinely admitted. Gemini liveness/503 and Cloudflare reconciliation evidence remain unchanged; no historical UNKNOWN is replayed. Formal `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remains unchanged.

### 2026-10-04 #73 semantic coherence and generated-state checks

- `beaef39` and `961a06f` add the bounded #73 checks without introducing a second lifecycle, scheduler, Provider registry, decode store, or Gate authority. The report now composes existing wait/wake, canonical lifecycle, `ExecutionRequirement`, `EffectiveRoute`, tier authority, Provider adapters, and model funnel contracts.
- Provider decode failures retain only bounded structural diagnostics: decoder branch, HTTP/content-type metadata, bounded key/kind/path shape, size bucket, and schema fingerprint. Gemini/Cloudflare malformed-envelope checks confirm that raw response values, exception text, secrets, and unnecessary model output do not cross the diagnostic boundary.
- Role preflight and dispatch are compared through one `ExecutionRequirement` projection; conflicting exact-route tier evidence fails closed; Operation/DevFarm lifecycle contradictions fail closed; field-presence and unsupported-capability semantics remain distinct; and the model funnel reports formal supply using exact route identity without treating bootstrap admission as formal supply.
- The state projection check reads `spec/v2/GATE_STATUS.json` as machine authority, verifies documented heads where repository history is available, reports shallow CI history as `LIMITED_SHALLOW_HISTORY`, and exposes an unrecorded newer implementation head as `sync_required`. A commit containing only the bounded Current State/plan projection is classified as docs-only, not as an unrecorded implementation. It does not promote or mutate a Gate. The first CI run exposed the shallow-checkout false failure; `79b6729` fixed it and `1828904` separated the projection-only classification, with exact-head CI green for both.
- Verification: `tests/v2` `1898 passed, 1 skipped` locally; semantic coherence focused scope `14 passed`; CLI `--with-model-funnel` PASS with `network_calls=false` and `gate_impact=UNCHANGED`; Architecture PASS; Compile PASS; credential/diff checks PASS. Exact-head `v2-core` run `37202681096` and `v2-provider-smoke` run `37202681121` succeeded; 3.10 non-applicable architecture/semantic/compile steps remain workflow-skipped by matrix design.
- Global judgment: #73 semantic acceptance is complete. Current formal funnel output is `formal_supply=0` / `independent_route_supply=0`, so #65 remains `PRECHECK_BLOCKED`; the next permitted action is one read-only WO-1 preflight after this docs sync, not a fresh root. Do not replay Cloudflare reconciliation request `d557ad58-029e-4245-9a55-4f687e28e972`, blind-retry prior Gemini 503/provider-unavailable identities, use paid fallback, or alter protected `spec/v2/GATE_STATUS.json`. `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remains unchanged.

### 2026-10-04 R9 execution checkpoint — Issues #64/#65

- `v2/bootstrap` is clean at `d23c721fe0a7f7f2d62388efee9fb16599058f32`. The implementation slice carries an explicitly observed Cloudflare no-charge quota record into the temporary DevFarm ResourcePool through the existing `ResourceLedger`; it does not invent headroom or enable unknown-quota routing. Focused affected-scope verification was `23 passed`. Exact-head CI passed for `v2-core` (`37138801835`) and `provider-smoke` (`37138801855`).
- A fresh bounded preflight observed `cloudflare:account / @cf/zai-org/glm-4.7-flash` with daily neurons `limit=10000`, `consumed=12`, `remaining=9988`, reset `2026-10-04T00:00:00Z`, and no-charge billing authority. The canonical fresh root then crossed admission and reached the external Planner request.
- Fresh root `72d47d4e-0fb2-4171-8f09-80eff1054241` stopped at the Cloudflare adapter with `provider_decode`, request identity `d557ad58-029e-4245-9a55-4f687e28e972`, and `requires_reconciliation=true`. Worker, Host Verification, Reviewer, deterministic Integration, and `CODE_INTEGRATED` continuation were not reached. The request is immutable and was not replayed; no paid fallback, credential/permission mutation, protected-file change, or Gate edit occurred.
- The current code already accepts the documented Cloudflare direct `result.response` and OpenAI-compatible `result.choices[0].message.content` forms. Because the bounded trial intentionally retained no raw provider payload, no evidence-backed decoder change is justified yet. The remaining issue is therefore a provider response-contract/liveness blocker requiring a new safe observation or external reconciliation, not a speculative repository rewrite.
- Issue #15 Control still projects `RUNTIME_ELIGIBLE=0`; Issue #64 records the earlier current route admission observation. These are kept distinct: the route was admitted for this fresh bounded attempt, but the formal protected Gate remains unchanged and the latest single-root trial is incomplete.

### 2026-10-04 R9 L2 admission checkpoint — Issues #64/#65

- The exact trusted no-charge `gemini:core / gemini-3.8-flash` route, classified L2 by the current capability/billing contract, was probed once through the existing bounded qualification path after the Cloudflare L1/formal-R9 contract mismatch was identified.
- The probe reached the Gemini generation boundary and stopped before a response with `HTTP 503 UNAVAILABLE` / current high demand. This is fresh external generation-liveness evidence, not Provider absence, credential failure, billing failure, or permission failure. No Worker, Host Verification, Reviewer, Integration, or continuation was started.
- The failed request was not replayed, no paid fallback or credential/permission mutation was used, and no protected Gate state was edited. Formal `RUNTIME_ELIGIBLE=0` and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remain unchanged. The next valid R9 action is a new exact L2 admission signal; until then the single-root work order is `PRECHECK_BLOCKED`.
- Detailed execution records are in Issues [#65](https://github.com/kinoko34077/dev_agent/issues/65), [#64](https://github.com/kinoko34077/dev_agent/issues/64), and authority Issue [#11](https://github.com/kinoko34077/dev_agent/issues/11). The bounded local `.devfarm` diagnostic contains no credential or raw Provider payload and is not canonical evidence.

### 2026-10-03 continuation checkpoint

- Issue #52 C2/C3/C4 are integrated on `90f0456`/`90f0456905e2a69223f477ff2f29eba1245c4422`: Gemini and OpenRouter now use bounded discovery composition; Groq, Mistral, and SambaNova enter the configured discovery pool when their existing credentials are present; local Ollama, Ollama Cloud, and Vercel use the same bounded candidate materialization path. Explicit model pins remain honored, while unpinned lanes expand only from discovered inventories and missing billing/qualification evidence remains fail-closed.
- Issue #52 focused verification passed for the accepted slices: configured-pool coverage reached 14 tests after the C4 identity expectation update, model-catalog expansion coverage remained 18 tests, and changed-scope AST/diff checks passed. Exact-head CI for `90f0456905e2a69223f477ff2f29eba1245c4422` passed `kernel (3.10)`, `kernel (3.11)`, and `provider-smoke`, including Architecture and Compile on the v2-core lane. No provider probe, credential mutation, billing inference, model-binding migration, or Gate change was made.
- Issue #52 C5 closes the remaining stale-pin path: environment-configured exact model pins now require a successful current inventory read; discovery failure or pin disappearance produces no runtime binding. Focused coverage was `60 passed` for `tests/v2/test_operation.py` and `26 passed` for Cloudflare dynamic admission plus model-catalog expansion. Post-merge exact-head CI at `0a0f38e1f021867b3381355dae6ee9468fc5464f` passed `kernel (3.10)`, `kernel (3.11)`, and `provider-smoke`.
- The next valid #52/R9 step is runtime admission evidence, not another repository-only discovery rewrite: `RUNTIME_ELIGIBLE=0` and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remain unchanged. A fresh Phase 8 single-root may start only after an exact current route passes the existing qualification, billing, quota, privacy, health, and role-admission gates; otherwise the remaining blocker belongs to the authorized evidence boundaries tracked in Issues #11/#40/#42/#50.
- PR #58 (`b1a03c89`) codifies the accepted #50/#52 behavior into the canonical multi-free-provider requirement: no-charge replenishing quota may use explicit conservative durable accounting, and every canonical Provider follows the common connection → current inventory → admission → selection → exact runtime-binding contract. Exact pins require current inventory confirmation and remain subject to ordinary admission; Provider-specific authentication/list/generation formats remain adapter-local.

- `40ba8a6f817df65f3eac777dfbb257264ad637fa` is pushed on `v2/bootstrap`; local and origin match and the worktree is clean. Exact-head `v2-core` and `provider-smoke` both completed successfully for this implementation slice. The full acceptance checks were therefore verified by CI rather than rerun locally.
- Issue #50 follow-up hardening closes a stale-headroom case: when a successful response on a conservative free-tier route does not expose bounded usage, the existing `ResourceLedger` now projects `remaining=0`, `block_reason=usage_unbounded`, and `blocked_until=reset_at`. Ordinary non-conservative resources are a no-op. No UNKNOWN replay, paid fallback, credential change, billing mutation, model-binding migration, or Gate edit is introduced.
- Focused verification for this slice: `tests/v2/test_free_tier_quota_ledger.py` (`10 passed`) and `tests/v2/test_provider_dispatch.py` (`11 passed`). Formal state remains `RUNTIME_ELIGIBLE=0` and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED`; the independent Cloudflare C1 identity/qualification evidence remains the external blocker tracked in Issue #50.
- A bounded Gemini catalog refresh found 244 candidate rows across four existing free bindings with identical model-ID sets. This remains candidate-only catalog evidence; it does not establish qualification, quota, billing, health, or `RUNTIME_ELIGIBLE`.
- A fresh `gemini:worker:free-3 / gemini-3.5-flash-lite` text/tool roundtrip completed with zero committed cost and no UNKNOWN/reconciliation. Quota remained `unknown_not_reported`, so the result is non-Gate `RUNTIME_BOOTSTRAP_ADMITTED` liveness only.
- Static evidence preflight is current-eligible `56/56`, but `0/56` at the 48-hour horizon because catalog, capability, and benchmark sources expire on 2026-10-04. This is an evidence-freshness boundary, not a claim that Gemini or Cloudflare is absent.
- Formal state remains `RUNTIME_ELIGIBLE=0`, `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED`; the next valid admission progress requires an authorized read-only evidence refresh or separately authorized quota/billing read authority.
- An approved local Host boundary started Ollama `0.33.3`, observed the installed local catalog, completed bounded `READY` and `ADAPTER_READY` responses from `qwen3.5:9b` through the real `OllamaProvider`, observed `size_vram=5490081790` while loaded with `keep_alive=10m`, then unloaded with `keep_alive=0` and confirmed `/api/ps` empty. This is fresh local provider/lifecycle evidence only; it does not establish strict admission or formal R9. Evidence: [`ollama-runtime-adapter-smoke-20261003.json`](../spec/v2/evidence/ollama-runtime-adapter-smoke-20261003.json).
- A new approved Host-boundary read-only catalog refresh observed `1,385` candidate rows across `13` existing bindings, including `gemini:worker:free-3` entries for `gemini-3.5-flash-lite`, `gemini-3.6-flash`, and `gemini-3.8-flash`, with catalog observations expiring `2026-10-10T06:27:09Z`. One unrelated Groq binding returned a bounded `HTTPError`; no credentials, billing, quota, qualification, canonical catalog, or routing state was changed. This is candidate catalog evidence only and does not establish `RUNTIME_ELIGIBLE`. Evidence: [`gemini-catalog-refresh-20261003-rerun.json`](../spec/v2/evidence/gemini-catalog-refresh-20261003-rerun.json).
- A single bounded no-charge qualification on the exact `gemini:worker:free-3 / gemini-3.5-flash-lite` route completed a text/tool roundtrip at `2026-10-03T06:34:03Z` with two model turns, one tool call, zero committed cost, no UNKNOWN/reconciliation, and `quota_status=unknown_not_reported`. This refreshes generation liveness only; it remains non-Gate `RUNTIME_BOOTSTRAP_ADMITTED` and does not establish `RUNTIME_ELIGIBLE`. Evidence: [`gemini-free3-qualification-20261003-rerun.json`](../spec/v2/evidence/gemini-free3-qualification-20261003-rerun.json).

### 2026-10-03 Issue #50 conservative free-tier admission checkpoint

- `40ba8a6` hardens the existing conservative ledger boundary: a known successful response with unbounded usage cannot leave stale positive headroom. The route is quarantined until its existing reset boundary and the normal quota projection records `usage_unbounded`; this is not a fabricated remaining-quota value and does not affect ordinary resources.
- The current implementation baseline is `40ba8a6`; the docs-only synchronization follows that implementation commit. The existing ResourceLedger persists a provider/binding/model/quota-domain/period keyed conservative free-tier ledger with idempotent debits, explicit `derived_conservative` authority, restart persistence, documented reset-boundary handling, and provider/local exhaustion hard-stop behavior.
- Cloudflare request usage preserves provider-reported neurons as authoritative when present; known model token usage is conservatively rounded and remains derived. The existing Router is prevented from reusing stale positive headroom after local exhaustion. No paid fallback, credential change, billing mutation, model-binding migration, or protected Gate edit was made. Issue [#50](https://github.com/kinoko34077/dev_agent/issues/50) remains open for the independent C1 requirement: fresh authorized dispatchable Cloudflare model identity and qualification.
- Focused quota/admission coverage and exact-head CI are green at the current SHA (`kernel (3.10)`, `kernel (3.11)`, `provider-smoke`). Formal state remains `RUNTIME_ELIGIBLE=0` and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED`.
- `c884fe2` adds the missing repository-only integration regression from the exact Cloudflare resource registration boundary through the existing Router and read-only admission evaluator. It confirms that current derived-conservative quota can reach formal eligibility when the exact model qualification and no-charge catalog facts are present; it does not supply the still-missing fresh external C1 model identity or generation evidence.

### 2026-09-28 Issue #40 Track B/C admission audit

- Track B confirms the exact Gemini `gemini:worker:free-3 / gemini-3.5-flash-lite` billing and qualification windows are current (`cost_minor=0`, daily hard-stop, billing expiry 2026-10-09; high-confidence L1/text qualification expiry 2026-10-15). The latest bounded generation observation remains `RUNTIME_BOOTSTRAP_ADMITTED`, with quota `unknown_not_reported`; it is not `RUNTIME_ELIGIBLE`.
- Official Google quota surfaces are separated: Service Usage exposes configured limits/overrides and requires `serviceusage.quotas.get`; Cloud Monitoring can expose usage time-series where the product publishes quota metrics. No separately authorized OAuth/IAM read was performed, and no remaining quota is inferred from limits, successful generation, or missing response headers. Evidence: [`r9-admission-track-bc-audit-20260928.json`](../spec/v2/evidence/r9-admission-track-bc-audit-20260928.json).
- Track C read-only audit still found no strict alternate route: Cloudflare has 65 discovered models and its configured `@cf/meta/llama-3.1-8b-instruct` binding now has a fresh bounded text/tool liveness observation, but no authoritative numeric quota telemetry. The existing configured-pool projection remains `RUNTIME_BOOTSTRAP_ADMITTED`/non-Gate; the qualification probe itself is liveness-only because it did not supply a quota domain. OpenRouter has 8 static candidates but exact billing/runtime evidence is incomplete; SambaNova has 7 discovered models but `BENCHMARK_MISSING`; Groq has no current catalog candidates. No credential change, paid route, or Gate change was performed. Evidence: [`cloudflare-runtime-liveness-refresh-20260928.json`](../spec/v2/evidence/cloudflare-runtime-liveness-refresh-20260928.json).
- `RUNTIME_ELIGIBLE=0` and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remain unchanged. Issue [#40](https://github.com/kinoko34077/dev_agent/issues/40) is the durable research handoff for the next separately authorized telemetry read or alternate-route evidence slice.

### 2026-09-28 current Host-boundary admission observations

- A fresh `gemini:core / gemini-3.8-flash` Host-process Planner shadow was rejected before Provider generation because the exact core identity is not exposed by the current configured Host pool. The Gemini Provider and direct core liveness evidence remain valid; this is a Host composition/configuration blocker, not a Provider-absence or quota result.
- The exact configured `gemini:worker:free-3 / gemini-3.5-flash-lite` lane is currently high-confidence L1/text, so an exact L2 Planner request correctly stopped with `no_route`. Free-tier status and model naming do not promote it to L2.
- A separate configured-pool/discovered-model L2 Planner request reached Provider generation and returned bounded `invalid_json` with no reconciliation requirement. This is the first current observation of the L2 output-contract/convergence layer, not a transport or quota conclusion.
- A fresh independent Cloudflare Critic correction request reached `provider_decode` with `reconciliation_required=true`. It is immutable and was not replayed. No Gate, credential, billing, permission, or routing authority changed. Bounded details are in [`phase8-current-host-admission-observations-20260928.json`](../spec/v2/evidence/phase8-current-host-admission-observations-20260928.json) and Issue [#40](https://github.com/kinoko34077/dev_agent/issues/40).
- A new, previously unprobed `gemini:worker:free-4 / gemini-3.8-flash` qualification identity reached the existing Gemini generation path and returned bounded `HTTP 503 UNAVAILABLE` due to current high demand. This is fresh generation-availability evidence, not Provider absence; no UNKNOWN/reconciliation result was replayed, and the route was not promoted. Do not retry this identity without a new external availability signal. Evidence: [`gemini-free-4-3.8-qualification-20260928.json`](../spec/v2/evidence/gemini-free-4-3.8-qualification-20260928.json).
- A distinct, previously unprobed `gemini:worker:free-5 / gemini-3.8-flash` identity completed the bounded text/tool roundtrip with two model turns, one tool call, successful effect intents, zero committed cost, and no UNKNOWN/reconciliation result. Quota remained `unknown_not_reported`, so this is non-Gate `RUNTIME_BOOTSTRAP_ADMITTED` liveness only; it is not `RUNTIME_ELIGIBLE` or formal R9 evidence. Evidence: [`gemini-free-5-3.8-qualification-20260928.json`](../spec/v2/evidence/gemini-free-5-3.8-qualification-20260928.json).
- The formal interpretation remains `RUNTIME_ELIGIBLE=0` and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED`; the completed local non-Gate chain is the current execution fallback. Further local or remote trials require a changed hypothesis or newly admitted route; do not replay the reconciliation-required request or retry the fresh `503` identity blindly.

### 2026-09-28 Gemini core lane composition and fresh Phase 8 Planner shape attempt

- `5759535` exposes the already qualified `gemini:core / gemini-3.8-flash` binding in the explicit Host configured pool when the existing `GEMINI_API_KEY` is present without requiring `GEMINI_PROJECT_ID`. The binding contains only non-secret metadata; qualification, billing, quota, privacy, health, and Gate authorities remain unchanged.
- A fresh Phase 8-shaped Planner request with exactly two Worker children and one `CODE_INTEGRATED` continuation saw the configured core lane from an approved Host process, then stopped with safe `provider_unavailable`. Host planning validation, the independent local qwen Critic, Workers, Reviewer, and Integration were not reached. The restricted-boundary predecessor stopped with WinError 10013 and was not replayed.
- This closes the local Host composition gap but does not establish stable Gemini L2 generation liveness. The result remains non-Gate `RUNTIME_BOOTSTRAP_ADMITTED`/unknown quota; `RUNTIME_ELIGIBLE=0` and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remain unchanged. Evidence: [`phase8-host-core-binding-planner-20260928.json`](../spec/v2/evidence/phase8-host-core-binding-planner-20260928.json).

### 2026-09-28 nested runtime-admission evidence diagnostic compatibility

- `06216f1` extends the read-only `diagnose_model_candidates.py --runtime-evidence` boundary to accept the existing multi-binding runtime snapshot envelope with bounded nested observations. When a row omits `provider_id`, the projection may use only the envelope's bounded `source.provider_id`; no identity or status is inferred from catalog rows.
- Focused diagnostic coverage is `14 passed`; the changed script compiles. The local full regression completed with `1,756 passed` and `1 skipped`; one unrelated secret-isolation test was transiently empty under the long run and passed when isolated. Exact-head CI for `06216f1` passed: v2-core kernel 3.10/3.11 with Architecture and Compile on 3.11, plus provider-smoke.
- Re-running the diagnostic with the saved `gemini-free-routes-runtime-refresh-20260928.json` snapshot now produces a bounded `RUNTIME_BOOTSTRAP_ADMITTED=1` projection and `RUNTIME_ELIGIBLE=0`; the diagnostic does not call Providers or change Gate/runtime authority. Evidence: [`diagnostic-multi-binding-runtime-envelope-20260928.json`](../spec/v2/evidence/diagnostic-multi-binding-runtime-envelope-20260928.json).

### 2026-09-28 Phase 8 Planner shape/liveness follow-up

- A fresh `gemini:worker:free-4 / gemini-3.8-flash` Planner with the existing local `qwen3.5:9b` Critic completed one bounded response-contract repair and Host planning validation. This proves the Planner failure-to-concrete-repair path can converge on an L2-shaped route, but the observation remains `RUNTIME_BOOTSTRAP_ADMITTED` with unknown quota and is not formal R9 evidence.
- A subsequent fresh Phase 8-shaped Planner request on the same free-4 identity returned safe `provider_unavailable`; a distinct free-5 / `gemini-3.8-flash` identity returned the same bounded `provider_unavailable`. Both stopped before Critic/Host validation, with no reconciliation requirement and no Worker dispatch.
- The current conclusion is `Provider exists` and `Planner contract can converge`, but `current L2 generation liveness=unstable`. The successful Planner shadow is not used to start Workers after the route becomes unavailable. Evidence: [`phase8-planner-free4-qwen-critic-20260928.json`](../spec/v2/evidence/phase8-planner-free4-qwen-critic-20260928.json) and [`phase8-planner-shape-liveness-20260928.json`](../spec/v2/evidence/phase8-planner-shape-liveness-20260928.json).
- `RUNTIME_ELIGIBLE=0` and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remain unchanged. Do not replay the provider-unavailable requests or the prior reconciliation-required Critic request; continue only on a newly observed stable route or the already verified local non-Gate chain.

### 2026-09-28 Gemini multi-binding runtime liveness refresh

- One bounded no-charge text qualification was run against each existing Gemini binding `free-2`, `free-3`, `free-4`, and `free-5`, all using the configured `gemini-3.5-flash-lite` model. Each request completed with one provider audit, one succeeded effect intent, zero committed cost, and no UNKNOWN/reconciliation replay.
- All four routes are therefore observed as `RUNTIME_BOOTSTRAP_ADMITTED` for the bounded text-only contract. None returned numeric quota telemetry (`quota_status=unknown_not_reported`), so none is `RUNTIME_ELIGIBLE`; this does not authorize formal R9 or alter the Gate. Evidence: [`gemini-free-routes-runtime-refresh-20260928.json`](../spec/v2/evidence/gemini-free-routes-runtime-refresh-20260928.json).
- This expands safe opportunistic non-Gate fallback coverage from one observed Gemini lane to four existing lanes without changing credentials, permissions, billing, routing authority, or the local policy (`qwen3.5:9b` primary, `gemma4:12b` fallback). Use the lanes serialized and only while their time-bounded static evidence remains current.

### 2026-09-28 Gemini core-binding runtime liveness refresh

- One bounded no-charge text/tool qualification against the already configured `gemini:core / gemini-3.8-flash` binding completed with two model calls, one tool call, two provider audits, two succeeded effect intents, and zero committed cost. No credential or raw Provider response was retained.
- The Provider returned no numeric quota observation (`quota_status=unknown_not_reported`). This confirms Provider existence and bounded generation liveness, but the probe is liveness-only and does not establish `RUNTIME_ELIGIBLE`; the configured-pool projection remains non-Gate `RUNTIME_BOOTSTRAP_ADMITTED`.
- This does not start formal R9, replay UNKNOWN work, change routing authority, or change the Gate. Evidence: [`gemini-core-runtime-liveness-refresh-20260928.json`](../spec/v2/evidence/gemini-core-runtime-liveness-refresh-20260928.json).

### 2026-09-28 admission diagnostic completeness

- `672ac67` closes a read-only diagnosis gap: `diagnose_model_candidates.py --summary` now evaluates the complete bounded current catalog by default. A caller that explicitly supplies `--limit` receives `diagnostic_truncated=true` when the result is partial; tabular output remains bounded by its existing default.
- The complete current snapshot is `1,358` rows: `56` static-eligible, `7` runtime-not-probed, and `0` runtime-eligible. Provider discovery counts are now not silently cut at the first 200 rows, so Track C comparisons cannot mistake an incomplete summary for an exhaustive audit.
- This is diagnostic-only. It does not promote a route, probe generation, infer quota, change routing, modify credentials/billing/permissions, replay UNKNOWN work, or change the Formal Gate.

### 2026-09-28 D1 canonical model-evidence refresh

- PR #30 merged the reviewed static evidence refresh into `v2/bootstrap` at `9a3160332be298fed87b385451f2907aad5756af` (reviewed head `7c7551fb7150ff46ccb820744587bc870adfa398`).
- The canonical four-layer set now contains catalog `1,358`, benchmark `8`, alias `992`, and capability `458` entries. The fresh 48-hour expiry preflight is PASS: static eligible `56 / 56`, the exact `gemini:worker:free-3 / gemini-3.5-flash-lite` identity is `ELIGIBLE` now and at the horizon, and no source is exhausted.
- GitHub Actions for the reviewed head passed: [`v2-core`](https://github.com/kinoko34077/dev_agent/actions/runs/36332395197) and [`v2-provider-smoke`](https://github.com/kinoko34077/dev_agent/actions/runs/36332395159). Local targeted evidence/diagnostic tests passed `25`; the broader `tests/v2` run passed `1,724` with `1` ACL-owned skip when excluding the known protected-budget fixture module.
- This is static evidence only. `RUNTIME_ELIGIBLE=0`, `RUNTIME_BOOTSTRAP_ADMITTED` remains non-Gate, and formal Phase 8 `LIVE_ACTIVATION=NOT_VERIFIED`; no Provider routing, quota, billing, qualification, credential, or protected Gate state was changed.
- D1, D2, D3, and D4 are complete for the current snapshot. Formal R9 remains blocked until a newly admitted `RUNTIME_ELIGIBLE` route is observed; no formal Gate or runtime eligibility was promoted.

### 2026-09-28 D4 static diagnostic vocabulary separation

- `8068007` changes only the read-only model-evidence diagnostic boundary: missing/expired static evidence is reported as `STATIC_EVIDENCE_MISSING`, and discovered non-text/specialized models as `STATIC_MODEL_UNSUPPORTED`.
- `RUNTIME_UNAVAILABLE` is now reserved for an explicit runtime admission observation. This prevents a missing catalog row or static specialization from being misread as a live Provider outage; Router, quota, billing, qualification, and generation behavior are unchanged.
- Focused admission/diagnostic verification is `45 passed`; the read-only full-catalog summary reports `56` static-eligible rows, `7` runtime-not-probed rows, and `0` runtime-unavailable observations on the current snapshot. Formal Gate and `RUNTIME_ELIGIBLE=0` remain unchanged. Detailed audit context is in Issue [#27](https://github.com/kinoko34077/dev_agent/issues/27).

### 2026-09-28 bounded Gemini free-route liveness refresh

- A bounded, no-charge qualification used the already-authorized exact identity `gemini:worker:free-3 / gemini-3.5-flash-lite`. The text/tool roundtrip completed with two provider audit records, two succeeded effect intents, and zero committed cost; no raw response or credential was retained.
- The provider returned no numeric quota observation (`quota_status=unknown_not_reported`). This is fresh generation-liveness evidence and an observed `RUNTIME_BOOTSTRAP_ADMITTED` route for the bounded qualification contract, but it remains outside `RUNTIME_ELIGIBLE`. It does not start formal R9, replay an UNKNOWN effect, or change the Gate. Evidence: [`gemini-worker-free-3-runtime-bootstrap-20260928.json`](../spec/v2/evidence/gemini-worker-free-3-runtime-bootstrap-20260928.json).
- Gemini free-tier operation remains opportunistic and serialized: do not hard-code RPM/RPD, rotate credentials, infer remaining quota, or treat discovery/model-list success as generation admission. Keep `qwen3.5:9b` as local primary and `gemma4:12b` as the only local fallback. Official operator references are [Gemini rate limits](https://ai.google.dev/gemini-api/docs/rate-limits), [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing), [Cloudflare Workers AI limits](https://developers.cloudflare.com/workers-ai/platform/limits/), and [Cloudflare Workers AI pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/).

### 2026-09-28 D3 post-429 quota quarantine recovery

- PR #38 merged the smallest recovery at the existing `QuotaRequalificationCoordinator` boundary: after an expired quota block, a successful probe with no numeric quota headers can persist a fresh UNKNOWN observation only for an exact current `trusted_catalog` no-charge hard-stop resource. The persisted record contains no fabricated limit, remaining, reset, ratio, or billing fact.
- Numeric zero/malformed quota telemetry, paid or tampered billing metadata, expired profiles, external/provider failures, and UNKNOWN/reconciliation paths remain fail-closed. The recovered resource is admitted only through the existing explicit UNKNOWN/bootstrap route; `RUNTIME_ELIGIBLE=0` and the formal Phase 8 Gate remain unchanged.
- D3 focused quota/router verification on the synchronized head is `61 passed`. Exact-head CI for PR #38 passed: [kernel 3.10](https://github.com/kinoko34077/dev_agent/actions/runs/36354320767), [kernel 3.11](https://github.com/kinoko34077/dev_agent/actions/runs/36354320767), and [provider-smoke](https://github.com/kinoko34077/dev_agent/actions/runs/36354320838). Detailed handoff remains in Issue [#34](https://github.com/kinoko34077/dev_agent/issues/34) and parent audit [#27](https://github.com/kinoko34077/dev_agent/issues/27).

### 2026-09-27 Host child bytecode-write boundary hardening

- `64878bd` sets `PYTHONDONTWRITEBYTECODE=1` for every bounded `HostProcessExecutor` child. This removes unnecessary repository-local `__pycache__` writes from the Host one-shot boundary and reduces the known shared-worktree Windows `WinError 5` ACL/tooling failure surface.
- The change does not alter Provider routing, timeout propagation, egress validation, reconciliation, Task authority, or formal Gate state. Evidence: [`host-child-bytecode-boundary-20260927.json`](../spec/v2/evidence/host-child-bytecode-boundary-20260927.json).
- Focused Host/DevFarm boundary verification is `28 passed`; in-memory compile and diff checks passed. This remains local non-Gate robustness evidence; `RUNTIME_ELIGIBLE=0` and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remain unchanged.

### 2026-09-27 Non-Gate bootstrap-admitted remote multi-role completion

- Under the explicit Human non-Gate authorization recorded on Issue #11, a fresh isolated root used the exact trusted no-charge `gemini:worker:free-3 / gemini-3.5-flash-lite` route for Planner and two non-overlapping Workers. Both Workers passed independent Host Verification; the existing deterministic integration boundary integrated both patches and released the `CODE_INTEGRATED` dependent continuation to completion.
- A distinct proposal-only local `qwen3.5:9b` Reviewer approved both Worker candidates. `gemma4:12b` remained an available fallback but was not used. Codex direct implementation count was `0`; no UNKNOWN or reconciliation effect was replayed; qwen was unloaded at terminal cleanup. Fresh identities and bounded execution details are recorded in [`phase8-bootstrap-admitted-nongate-20260927.json`](../spec/v2/evidence/phase8-bootstrap-admitted-nongate-20260927.json): root `73170efc-8121-4138-9eae-61ac8d469bb1`, run `phase8-a56e0a92da914e5e9d4c2e4d656111b9`, continuation `eb36cb31-3e20-5a50-baa2-a65f86bfe23c`.
- `985e449` also makes the Reviewer prompt explicitly require literal task/attempt identities and a non-empty rationale; its changed-boundary test is `7 passed`. The bounded trial result is `RUNTIME_BOOTSTRAP_ADMITTED` / `non_gate_result=VERIFIED`, not `RUNTIME_ELIGIBLE` and not formal Phase 8 activation. `D9_DOGFOOD=VERIFIED`, `D9_PRODUCTION_DEPLOYMENT=DEFERRED_NOT_READY`, `PHASE8_PREPARATION=PREPARATION_ONLY`, and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED` remain unchanged.

### 2026-09-27 Read-only Provider catalog refresh

- A Host-boundary, discovery-only refresh using the repository binding manifest produced a candidate snapshot with `1,358` model entries across `13` refreshed bindings: Cloudflare `65`, Gemini `366`, Mistral `46`, Ollama `8`, Ollama Cloud `17`, OpenRouter `458`, SambaNova `7`, and Vercel `391`. The exact `gemini:worker:free-3` binding exposed `61` model IDs, and Cloudflare exposed `65`.
- Groq was the sole discovery failure: bounded `HTTPError`, projected as `transport_unclassified` with an unknown transport stage. No credential, raw Provider response, or endpoint payload was persisted. Evidence: [`model-catalog-r9-refresh-20260927.json`](../spec/v2/evidence/model-catalog-r9-refresh-20260927.json).
- This is candidate-only discovery evidence. It was not merged into the canonical model catalog and does not establish quota, qualification, health, or generation readiness. The existing `RUNTIME_BOOTSTRAP_ADMITTED`/`RUNTIME_ELIGIBLE=0` interpretation and Formal Gate remain unchanged.

### 2026-09-27 Transport-stage provenance hardening

- `3a9b82b` fixes a diagnostic overstatement at the shared Provider boundary: an opaque socket/local-policy failure such as Windows `WinError 10013` no longer inherits the adapter's pre-connect `response_wait` marker. It is projected as `unknown` unless a lower-level cause or explicit observation proves a later stage; known DNS, connect refusal, connection reset/abort, response-read timeout, and explicitly recorded stages remain classified.
- The change is diagnostic-only. It does not alter routing, retry, failover, reconciliation, credential, or Gate authority. Bounded evidence is recorded in [`transport-stage-provenance-20260927.json`](../spec/v2/evidence/transport-stage-provenance-20260927.json).
- Verification: affected boundary `35 passed`; related adapter tests `48 passed`; full `tests/v2` `1716 passed, 1 skipped`; Architecture and compile passed. The one skip is the existing Windows ACL-owned budget reservation test. Formal `RUNTIME_ELIGIBLE=0`, `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED`, and D9 Production Deployment deferred status remain unchanged.

### 2026-09-27 Phase 8 continuation preflight and local-first trial

- `8a8204c` adds a Host-owned Phase 8 shape check that rejects Provider capabilities on a deterministic `CODE_INTEGRATED` continuation. This prevents a malformed proposal from reaching RuntimeCoordinator and parking late on `resource:no_route`; the normal `phase8_production` composition remains Provider-independent for this continuation.
- Focused coverage for the changed boundary is `11 passed`; `git diff --check` and focused Python compilation passed. Exact-head CI for `8a8204c` is green: [kernel 3.10/3.11](https://github.com/kinoko34077/dev_agent/actions/runs/36297957792) and [provider-smoke](https://github.com/kinoko34077/dev_agent/actions/runs/36297957861).
- A fresh ownership-safe local root using qwen3.5:9b primary and gemma4:12b fallback reached Host Verification for both Workers, where malformed/missing-symbol model patches were correctly rejected (one missing `OllamaProvider` export; one unterminated string literal). Reviewer, integration, and dependent continuation were not claimed. No Codex direct implementation, remote generation, UNKNOWN replay, or Gate change occurred; local models were unloaded after the trial. This bounded result is recorded in Issue #11 and keeps `OLLAMA_LOCAL_E2E=PARTIAL_BLOCKED`.
- Current configured remote admission is more precise after #26: three exact trusted no-charge routes are `RUNTIME_BOOTSTRAP_ADMITTED`, three Gemini lanes are `RUNTIME_UNKNOWN`, and no route is `RUNTIME_ELIGIBLE`. The bootstrap status is not numeric quota or generation readiness. The formal Gate remains `D9_DOGFOOD=VERIFIED`, `D9_PRODUCTION_DEPLOYMENT=DEFERRED_NOT_READY`, `PHASE8_PREPARATION=PREPARATION_ONLY`, and `PHASE8_LIVE_ACTIVATION=NOT_VERIFIED`.

### 2026-09-27 Host Verification repair and local E2E completion

- `af0e242` connects the existing Host Verification rejection to one bounded, Host-derived `ConcreteFailureSpec`/`RepairDirective` rework attempt. Syntax/import failures are projected as `FORMAT_PATCH`; other bounded verifier/test failures are projected as `SEMANTIC_TEST`. A recurrent Host failure is handed to the configured local fallback through a fresh manifest; provider transport, UNKNOWN, reconciliation, security, and authority failures remain outside this repair lane.
- A fresh Ollama-only root completed the full non-Gate local chain: qwen3.5:9b Planner; two non-overlapping Workers; Worker A bounded Host repair plus Gemma4:12b fallback; Host Verification; proposal-only Reviewer/final Host decision; deterministic integration; `CODE_INTEGRATED` continuation; terminal root. Codex direct implementation count was `0`, and `ollama ps` was empty after cleanup. Evidence: [`phase8-local-host-repair-e2e-20260927.json`](../spec/v2/evidence/phase8-local-host-repair-e2e-20260927.json) and Issue #11.
- Changed-boundary tests are `2 passed`; Phase 8 production execution regression is `10 passed`; compile and diff checks passed. Exact-head CI for `af0e242` is green: kernel 3.10/3.11 and provider-smoke.
- This closes the bounded local E2E slice as `OLLAMA_LOCAL_E2E=VERIFIED_NON_GATE`; it does not promote Phase 8. No exact free/no-charge remote route is currently `RUNTIME_ELIGIBLE`, so the formal Gate remains unchanged.

### 2026-09-27 Runtime admission diagnostic compatibility

- `37faaf6` makes the read-only `diagnose_model_candidates.py` boundary accept the existing configured-pool runtime evidence envelope (`runtime_snapshot.observations`) while preserving the strict exact-identity/status runtime contract. Bounded diagnostic-only fields such as `reason` are not promoted into runtime authority.
- The configured-pool projection now runs successfully: the exact `gemini-3.5-flash-lite` candidate remains `RUNTIME_UNKNOWN`, the exact 3.6/3.8 candidates remain `RUNTIME_UNAVAILABLE`, and `RUNTIME_ELIGIBLE=0`. No network, generation, credential, or runtime state mutation was performed.
- Focused diagnostic coverage is `12 passed`; exact-head CI for `37faaf6` is green: kernel 3.10/3.11 and provider-smoke.

### 2026-09-27 #26 admission blocker audit and bounded bootstrap projection

- `c88714f` records the read-only #26 audit: Gemini has no numeric quota telemetry producer, the diagnostic evaluator was stricter than the existing trusted no-charge dispatch bootstrap, the configured candidate scope omitted telemetry-capable remote bindings, and exact 3.6/3.8 resources are absent from the current operator pool. The audit does not change credentials, billing, quota, generation, or Gate authority. Full report: [`eligible-blocker-audit-20260927.md`](audits/eligible-blocker-audit-20260927.md).
- `cfb0e2a` adds `RUNTIME_BOOTSTRAP_ADMITTED` as a distinct read-only observation when the existing Router selects an exact trusted no-charge route only with `allow_unknown_quota=True`. It never maps that state to `RUNTIME_ELIGIBLE`, never fabricates quota headroom, and keeps qualification, billing, health, freshness, and blocked-quota gates intact.
- A fresh isolated configured-pool projection observed 8 resources (6 remote) with `RUNTIME_BOOTSTRAP_ADMITTED=3`, `RUNTIME_UNKNOWN=3`, `RUNTIME_ELIGIBLE=0`, no network call, and no generation attempt. Evidence: [`model-runtime-admission-bootstrap-20260927.json`](../spec/v2/evidence/model-runtime-admission-bootstrap-20260927.json).
- This fixes the diagnostic mismatch without silently changing #11's formal admission contract. Formal R9 remains pending either a current runtime-owned numeric quota/generation-ready route or an explicit Human/spec decision to authorize a separate non-Gate bootstrap-admitted trial.

### 2026-09-27 Issue #15 admission synchronization

- PR #16 is integrated at `81e47cea6500d9bdd8ad0cdd717f9e734d5e8a3a`; PR #17 synchronized the repository evidence/docs at `59b2c7413db3f00a0fa6c8a08a08721bd3f83d22`. The PR-head v2-core and provider-smoke checks were green.
- Static diagnostics distinguish `RUNTIME_NOT_PROBED`, `RUNTIME_UNAVAILABLE`, `RUNTIME_UNKNOWN`, and `RUNTIME_ELIGIBLE`; the evaluator is read-only and delegates to existing `RoutingSnapshot` / `ResourceRouter.choose`.
- A more informative read-only snapshot of the existing configured pool was composed in an isolated temporary state through `OperationService.open` with configured-pool opt-in. It contained 8 configured bindings/resources (Cloudflare, four Gemini lanes, two Ollama locals, and OpenRouter), 6 configured quota domains, and 0 quota observations; no generation call.
- The four exact static/billing/qualification-admitted Gemini candidates evaluated as: `gemini:worker:free-3 / gemini-3.5-flash-lite = RUNTIME_UNKNOWN` because the exact resource exists without a current quota observation; the other three 3.6/3.8 identities = `RUNTIME_UNAVAILABLE` because those exact model resources are not present in the current configured pool composition. No candidate is `RUNTIME_ELIGIBLE`; generation readiness remains unestablished.
- The earlier local ledger snapshot with one fake resource is retained as historical evidence and is superseded for current configured-pool interpretation by [`model-runtime-admission-configured-pool-20260927.json`](../spec/v2/evidence/model-runtime-admission-configured-pool-20260927.json). Neither snapshot proves all configured Gemini credentials/routes unusable, and neither is a generation result.
### 2026-09-27 Bounded Gemini generation-readiness observation

- The existing trusted free qualification boundary completed one `gemini:worker:free-3 / gemini-3.5-flash-lite` text/tool roundtrip in an isolated temporary state. The bounded result contained two model calls, one tool call, two provider audit records, and valid Gemini thought-signature receive/replay counts.
- The provider returned no numeric quota observation. Therefore the exact configured route remains `RUNTIME_UNKNOWN`, not `RUNTIME_ELIGIBLE`; current free-quota remaining is unknown and no quota value is inferred.
- This is generation-readiness evidence for the bounded qualification contract only. It is not full Planner/Worker/Reviewer role readiness, not a fresh R9 root, and does not change the Formal Gate. Evidence: [`gemini-free3-generation-readiness-20260927.json`](../spec/v2/evidence/gemini-free3-generation-readiness-20260927.json).
### 2026-09-27 Local reconciliation and opportunistic Gemini policy

- PR #22 is integrated at `fbe4a766dabca5b424bb4e98cd765b404703030d`. It makes the invalid-JSON Repair Directive concrete without changing Host authority, Provider routing, UNKNOWN handling, or Gate state; the focused refinement check was `26 passed` and exact-head `v2-core` / `provider-smoke` were green.
- The local runtime-admission files were content-identical to the already integrated PR #16 implementation; no duplicate merge was made. The remaining local pre-existing changes are intentionally preserved in the shared worktree and are not represented as accepted remote state.
- Operational Gemini policy is opportunistic: use the trusted no-charge route while a fresh bounded generation attempt succeeds, but do not rotate keys, bypass quota, replay UNKNOWN effects, or infer remaining free quota. A fresh `gemini:worker:free-3 / gemini-3.8-flash` Planner attempt reached the Provider and produced an observed `invalid_json` response-contract failure; a subsequent bounded attempt observed `provider_unavailable`. Generation liveness was observed, but current stable runtime admission remains unknown/unavailable rather than `RUNTIME_ELIGIBLE`.
- The Gemini API documents rate limits as project-scoped RPM/TPM/RPD controls and does not provide a repository-side remaining-quota value; the repository therefore records quota as unknown unless the existing runtime authority observes it.
- Phase 8 remains `LIVE_ACTIVATION=NOT_VERIFIED`; no fresh multi-role root was claimed from these Planner-only observations.

### Verified now

- Deterministic local composition reaches Planner validation, two non-overlapping Workers, independent Host Verification, proposal-only review, deterministic Integration, `CODE_INTEGRATED` release, and an existing RuntimeCoordinator continuation. Provider responses are fixtures, so this is non-Gate evidence.
- The fresh qwen3.5:9b / Gemma4:12b local L1 root at `af0e242` completed the multi-role chain with bounded Host repair/fallback, terminal continuation, and Codex direct implementation `0`; this is non-Gate evidence.
- The fresh Gemini bootstrap-admitted root above is a separate non-Gate remote observation. It must not be merged into the formal R9 admission ledger or used to infer numeric quota headroom or stable generation liveness.
- Worker preflight and failure-safe local model cleanup are integrated. Cleanup failures remain bounded diagnostics and cannot mask the result or original exception.
- Discord remains a thin Core adapter. Local composition is verified; real-client typing, active NOTE/history/WAIT, CHAT/follow-up, HumanRequest/Approval, restart/offline, and Thread E2E remain unverified.

### Active blockers

1. Formal Phase 8 still requires a current generation-ready qualified Provider route, real Provider multi-role evidence, independent Host Verification/deterministic Integration, and exact-head CI for that benchmark revision.
2. Issue #26 is integrated as a diagnostic-only clarification. The current isolated configured-pool projection has 3 `RUNTIME_BOOTSTRAP_ADMITTED`, 3 `RUNTIME_UNKNOWN`, and 0 `RUNTIME_ELIGIBLE` remote routes. Bootstrap admission is not a numeric quota observation or generation result; it does not authorize formal R9 under the current #11 contract.
3. Windows shared-worktree `WinError 5` during ordinary pycache writes is a local ACL/tooling boundary; verification uses a temporary pycache prefix and does not treat it as a runtime or Provider failure.

### Deferred and next action

- D9 Production Deployment (OS Guardian, Task Scheduler, reboot/deployed recovery) remains Human-deferred. R10/Stage 6/Stage 7/Stage 8 remain behind Phase 8 activation.
- #71's shared canonical Operation/DevFarm lifecycle slice is accepted at `cf6e719` after exact-head CI. Continue the structural order with #72 (bounded model-evidence / qualification supply funnel), then #73, before any fresh #65 R9 root. The bounded local E2E chain remains non-Gate evidence; remote liveness/admission is still observation-bound. Do not blind-retry or replay UNKNOWN effects, and do not treat `RUNTIME_BOOTSTRAP_ADMITTED` as formal eligibility.
- The chronology-heavy sections below are historical detail. The pre-compaction handoff is indexed at [`docs/archive/current-state/2026-09-26-pre-compaction.md`](archive/current-state/2026-09-26-pre-compaction.md).

## Historical detail retained from the pre-compaction snapshot

The following section is retained for traceability only. Its branch/head values
describe the pre-compaction snapshot, not the current accepted `v2/bootstrap`
head above. Use the handoff projection and canonical Issue/PR/Evidence records
for present state.

| Field | Value |
| --- | --- |
| Branch | `phase8/worker-contract-preflight-issue9` (PR #12; target `v2/bootstrap`) |
| Current remote HEAD at last implementation sync | `542bdc2` (`test: cover phase8 cleanup boundary failure`) |
| Latest implementation branch HEAD | `542bdc2` (`test: cover phase8 cleanup boundary failure`) |
| Latest committed implementation baseline | `542bdc2` (`test: cover phase8 cleanup boundary failure`) |
| Current local implementation slice | Issue #9 now binds the minimal local Worker schema to exact outbound paths, preserves concrete repair facts, enforces the two-Worker production shape, releases idle local Worker models before a distinct local Reviewer, and records cleanup-boundary failures as bounded diagnostics without masking the original execution result or exception. |
| Latest evidence baseline | `phase8-local-lifecycle-cleanup-20260926.json`, `phase8-local-independent-reviewer-20260926.json`, `phase8-local-e2e-20260926.json`, `phase8-worker-contract-fallback-20260926.json`, `phase8-planner-concrete-failure-handoff-20260926.json`, `devfarm-worker-contract-preflight-20260926.json`, and `model-catalog-r9-refresh-20260926.json` |
| Implementation/evidence baseline | `542bdc2` is the current non-Gate reliability slice for bounded local Phase 8 execution cleanup after success or execution failure, with a focused regression proving cleanup-boundary errors cannot mask the result. This sits alongside the fresh qwen3.5:9b Planner/Worker and distinct proposal-only Gemma4 Reviewer root evidence. Exact-head v2-core/provider-smoke CI is green; it does not claim remote generation admission, L2 qualification, Discord live E2E, or Phase 8 activation. |
| Worktree | clean after this docs/evidence synchronization |
| Local regression | Current failure-path/lifecycle focused tests: `45 passed`; exact-head v2-core/provider-smoke CI for `542bdc2` is green. The earlier full-suite observation and targeted repair reruns remain recorded in the owning Issue/PR. |
| Architecture | `ARCHITECTURE_PASS` |
| Compile | PASS via in-memory compile of 449 Python files; exact-head CI compile also PASS; shared worktree pycache writes remain avoided because of the known WinError 5 ACL boundary |
| Exact-head CI | implementation `542bdc2`: [v2-core](https://github.com/kinoko34077/dev_agent/actions/runs/36240412724) and [provider-smoke](https://github.com/kinoko34077/dev_agent/actions/runs/36240412688) PASS; v2-core kernel 3.10/3.11, Architecture, and Compile steps passed where applicable. |
| Gate source | [`spec/v2/GATE_STATUS.json`](../spec/v2/GATE_STATUS.json) and exact-head external CI; this document does not promote a Gate |

The pre-consolidation and earlier milestone snapshots remain in
[`docs/archive/`](archive/), while this document describes only the current
state. Detailed requirements and decisions stay in their owning documents.

## Verified capabilities

- Group D boundary: `client_session_key`, provider `external_session_id`, bounded artifact references, replay/reconciliation projection, and explicit `BackendDiscoveryAuthority` with identity/fingerprint checks. `CodexExecBackend` has no formal post-restart discovery mechanism; absent or mismatched explicit authority closes to `UNKNOWN` and does not guess from artifacts or thread IDs. See [`codex-session-restart-discovery-20260914.json`](../spec/v2/evidence/codex-session-restart-discovery-20260914.json).
- Daily Supervisor path: Free L1 Worker dispatch, Host Verification, compact ReviewPacket, durable ReviewDecision, REWORK manifest, dependency release, and deterministic Host integration have existing D1/D2 evidence. A second, different bounded documentation slice was also Planner-originated, Worker-integrated, and recorded with zero Codex direct implementation in [`d2-dogfood-doc-note-20260914.json`](../spec/v2/evidence/d2-dogfood-doc-note-20260914.json).
- Planner/model evidence boundary: strict JSON proposal handling, Host-only planning validation/bridge, explicit Model Catalog, alias, Benchmark, Capability, qualification, billing, privacy, quota, and health separation, plus bounded same-tier failover. UNKNOWN outcomes remain reconciliation-only and L1 is not an automatic Planner downgrade.
- Local weak-model convergence: fresh root `ollama-local-fresh-73d92bd-20260923` produced a qwen3.5:9b Planner proposal and Host planning validation PASS, then exercised qwen correction, latest Directive rebind, recurrence detection, Gemma4 fallback, and independent Host Verification. Both Worker scopes failed Host verification on generated syntax, so Reviewer/integration/dependent continuation were not reached. Evidence: [`ollama-local-fresh-root-rebind-20260923.json`](../spec/v2/evidence/ollama-local-fresh-root-rebind-20260923.json). `OLLAMA_LOCAL_E2E=PARTIAL_BLOCKED`; formal Phase 8 remains unchanged.
- Operational self-heal local slice: the existing `RuntimeCoordinator` now keeps a Human-blocked Task durably in `WAITING_HUMAN`, polls an injectable `HumanInteractionPort`, consumes only an exact one-shot response, and continues unrelated READY work. `CodexMcpHumanAdapter` is explicitly `HUMAN_REQUIRED` and accepts only a correlated `human` response; `CodexMcpExpertAdapter` is `PROPOSAL_ONLY` and cannot approve, integrate, mutate Git, or promote a Gate. `SelfUpdateService` composes trusted-ref checks, preflight, pinned release materialization, existing rolling health, durable failed-candidate suppression, and LKG rollback. `start-dev-agent.bat` launches the existing foreground coordinator without OS registration. Evidence: [`operational-human-assist-self-update-local-20260923.json`](../spec/v2/evidence/operational-human-assist-self-update-local-20260923.json). This is non-Gate local operational evidence; external Codex MCP E2E and OS startup remain unverified/deferred.
- Discord Human UI local composition: the optional `discord.py` boundary provides bounded acknowledgements/rendering, numeric identity and repository scope checks, durable SQLite channel/thread→root/run pointers, restart-safe message idempotency and delivery metadata, exact `HumanInteractionPort` response correlation, proposal-only Approval delegation, and standard runner composition into the existing Operation and Process Coordination boundaries. Unauthorized, bot, malformed, and duplicate messages are silent; accepted read queries render a bounded status projection. The ignored local `.env` contains operator configuration and the Bot Token only; no token is committed, logged, or recorded in Evidence. Gateway login, `on_ready`, and application-command synchronization were observed again after `1cbf104`; a same-day predecessor trace also recorded authorized Human Gateway-message metadata, bounded `NEW_REQUEST`/Core ingress, and RuntimeCoordinator execution without retaining raw content. Typing-screen, active-run intervention, HumanRequest/button round-trip, and restart/offline delivery remain live-client observations pending. Evidence: [`discord-gateway-login-20260923.json`](../spec/v2/evidence/discord-gateway-login-20260923.json), [`discord-core-runner-composition-20260923.json`](../spec/v2/evidence/discord-core-runner-composition-20260923.json), and [`discord-ux-history-20260923.json`](../spec/v2/evidence/discord-ux-history-20260923.json).
- Discord outbound projection: the standard runner now starts one read-only `DiscordOutboundPublisher` after Gateway readiness. It observes existing SQLite HumanRequest/task/event records, resolves existing channel/thread pointers, renders bounded progress and HumanRequest messages, and records delivery keys through existing Discord metadata so re-entry does not replay them. A transient observation/send error is isolated to the next bounded projection pass. The standard runner now injects a Core-owned Approval view/submit boundary; the publisher still never creates approval authority. This is local projection evidence, not live Discord message/button E2E. Evidence: [`discord-outbound-projection-20260923.json`](../spec/v2/evidence/discord-outbound-projection-20260923.json).
- Discord operational routing: `639d903` makes plain text context-sensitive: an active non-terminal binding routes to the existing NOTE coordination boundary, while an unbound or terminal binding starts a new Operation request; explicit `/parallel`, `/interrupt`, `/cancel`, and status commands retain precedence. PARALLEL uses the existing child Operation boundary when a binding exists, CANCEL uses a task-only Core cancellation path without stopping the RuntimeCoordinator, and NOTE/PARALLEL/INTERRUPT retain distinct durable mailbox kinds. SQLite schema version 9 stores only Discord UI scope pointers (`/dir` and `/file`) and delivery/request reverse lookup; selected scope is passed to Core as structured input. HumanRequest replies correlate from Discord reply message ID before ordinary ingress, finite answers use proposal-only buttons, and free text uses a bounded response marker. The `9888d75` Core boundary now consumes `INTERRUPT` at a cooperative checkpoint, runs one immutable interrupt child, and restores the parent only after terminal completion; standard-runner Approval buttons delegate to exact Core approval references with one-shot semantics. Outbound projection records only a bounded error category and health state. Real Discord client ingress, intervention, HumanRequest, Approval, and restart/offline delivery remain unverified. Evidence: [`discord-operational-routing-20260923.json`](../spec/v2/evidence/discord-operational-routing-20260923.json) and [`discord-core-interrupt-approval-20260923.json`](../spec/v2/evidence/discord-core-interrupt-approval-20260923.json).
- Discord UX/history slice: `c326c9b` centralizes regular Bot sends behind a two-second typing/serialization boundary, shortens acknowledgements, formats progress/status/HumanRequest sections, and attaches bounded sanitized same-channel/thread context to new Core inputs and active-run NOTE coordination. NOTE context is carried by the existing Coordination mailbox `artifact_refs` as an immutable bounded artifact; it is not a new conversation store and is not replayed as a Task or command. HumanRequest Reply correlation remains earlier than ordinary NOTE routing. The existing outbound publisher remains latest-only and Core-owned; Discord does not gain a scheduler, retry engine, Task state, or Approval authority. See [`discord-ux-history-20260923.json`](../spec/v2/evidence/discord-ux-history-20260923.json).
- Discord conversation runtime slice: `d7cdb6d` adds verified JSONL.gz archival and bounded read-only search for the existing SQLite conversation log; `67a5a3d` connects proposal-only plain-text intents (`CHAT`, `FOLLOW_UP`, and bounded `WAIT`) to the existing Discord/Core boundary. User waits use `OperationService.submit_delayed`, `DurableQueue.defer_queued_until`, and the existing Runtime maintenance wake with a one-hour cap; no Discord timer, scheduler, or second queue is introduced. `CHAT` creates no Task, active follow-up remains NOTE, and malformed intent proposals fall back to deterministic routing. Local wait/intent/archive tests pass; live 20-second Discord wait and all real-client round trips remain unverified. Evidence: [`discord-conversation-runtime-20260924.json`](../spec/v2/evidence/discord-conversation-runtime-20260924.json).
- Discord conversation runtime hardening: `c00f6ab` accepts the production `task.completed` payload key `text` while retaining the historical `text_segments` alias, so final natural-language responses reach the existing outbound projection. `1b547c4` preserves bounded numeric Discord reply references in inbound/history rows and records HumanResponse acknowledgements after send. `79823e0` makes active-run WAIT explicit as `WAIT_DEFERRED` until a cooperative Core checkpoint can own parent park/resume, and invokes the existing verified archive function from the bounded outbound projection pass without adding a scheduler. Live wall-clock wait and real Discord client round trips remain unverified.
- Discord conversation-runtime next slice (`950baaf`): active-run WAIT now records a bounded Core-owned delay request and parks at a cooperative RuntimeCoordinator checkpoint with `WAITING_DEPENDENCY`/`user_delay` metadata; deferred and failed WAIT acknowledgements remain distinct from a scheduled wait. Conversation context preserves bounded message identity, timestamps, speaker metadata, reply references, message kind, root, and run; reply ancestors can be selected outside the recent window. Existing SQLite schema version 11 stores only per-channel/thread history-sync cursors for bounded initial seed and incremental sync; sync writes Conversation Log context only and never replays ingress, NOTE, HumanResponse, or Approval. Archive maintenance is throttled inside the existing outbound projection pass, ordinary Bot acknowledgements are logged only after a successful send, and completion text suppresses a duplicate generic progress line. Terminal reference follow-up carries prior root/run pointers, while CHAT remains bounded read-only and archive lookup is marker-triggered. Local Discord tests and full regression pass. A real Discord new delayed-wait ingress reached durable waiting and did not resume before its recorded `wake_at`; it later completed after an existing RuntimeCoordinator `once` recovery boundary. Continuous `serve` wake for that exact request is not claimed because the prior runtime generation was fenced during recovery. The current working-tree runner and RuntimeCoordinator generation 7 are READY. Active-run WAIT, active NOTE/history/CHAT/follow-up, HumanRequest/Approval round trips, restart/offline delivery remain unverified. Exact-head CI for `950baaf` is green.
- Discord Human UI MVP finalization (`93aee79`): incremental history cursor advancement now follows the last actually fetched full page and cannot skip a backlog tail; pending HumanRequest and Approval components use bounded stable custom IDs and restore through existing delivery metadata; Thread commands/components authorize against the parent channel; HumanRequest choices use buttons/select/reply fallback without changing the complete Core decision; an optionally configured existing Provider/admission boundary supplies proposal-only semantic intent with deterministic fallback; CHAT remains read-only; successful sends reconcile missing Conversation Log rows without resending; archive maintenance exposes bounded attempt/success/error state and verifies gzip/JSONL/count/SHA before active deletion; long final responses use bounded indexed chunks. Local focused Discord coverage, full regression, Architecture, compileall, and exact-head CI are green. Gateway/on_ready/ordinary ingress observations remain inherited; typing visual, active NOTE/history/WAIT, CHAT/follow-up, HumanRequest/Approval, restart/offline, and Thread live-client round trips remain `NOT_VERIFIED` because no interactive Discord client observation was available in this slice. Evidence: [`discord-mvp-finalization-20260924.json`](../spec/v2/evidence/discord-mvp-finalization-20260924.json).
- 2026-09-23 local Worker follow-up: qwen3.5:9b progressed from invalid JSON to an allowed-path violation, then recurred to the original invalid-JSON signature. The latest directive was rebound into a fresh gemma4:12b attempt, whose file replacement passed independent Host Verification and its focused checks. A separate non-overlapping qwen9 task reached `read_timeout` at `response_wait`; it was closed as reconciliation-required without Gemma fallback or replay. Reviewer, integration, and dependent continuation were not reached. Evidence: [`ollama-local-worker-rebind-followup-20260923.json`](../spec/v2/evidence/ollama-local-worker-rebind-followup-20260923.json). `OLLAMA_LOCAL_E2E=PARTIAL_BLOCKED`; formal Phase 8 remains unchanged.
- 2026-09-23 local Host timeout follow-up: `HostProcessExecutor` now propagates its existing bounded timeout to the static child Ollama binding through `OLLAMA_TIMEOUT_SECONDS`; the focused regression proves a 180-second Host bound reaches the child instead of silently using the 30-second adapter default. A fresh qwen9 Worker attempt then produced deterministic output-contract failures rather than the prior read-timeout observation. Gemma4 produced a Host-verified patch for task A; task B failed Host Verification first on the export contract and then on syntax after a concrete fresh repair. No Reviewer, integration, dependent continuation, third model, or UNKNOWN replay occurred. Evidence: [`ollama-local-timeout-convergence-20260923.json`](../spec/v2/evidence/ollama-local-timeout-convergence-20260923.json). `OLLAMA_LOCAL_E2E=PARTIAL_BLOCKED`; formal Phase 8 remains unchanged.
- Model inventory operation: the read-only catalog refresh recorded 1,297 identities with bounded provider metadata, while `diagnose_model_candidates.py --all --summary --json` reports admission reasons without exposing secrets or raw provider responses. Discovery remains observation-only; exact downstream admission is unchanged. See [`model-catalog-refresh-20260915.json`](../spec/v2/evidence/model-catalog-refresh-20260915.json).
- 2026-09-24 read-only model evidence refresh: the explicit discovery bindings produced a create-only candidate with 8 local Ollama entries, including `qwen3.5:9b`, `gemma4:12b`, and `qwen3.5:4b`. Remote discovery bindings returned bounded `URLError` observations in this environment. The candidate was not merged into canonical evidence and grants no routing admission. The current diagnostic projection remains 232 catalog rows, 32 static-eligible, 5 runtime-unknown, and 0 final runtime-eligible Gemini rows. Evidence: [`model-catalog-r9-refresh-20260924.json`](../spec/v2/evidence/model-catalog-r9-refresh-20260924.json).
- 2026-09-24 external Provider access diagnostic: bounded read-only model-list calls to Gemini and Cloudflare from the operator-identified restricted execution boundary stopped before a Provider response as `local_network_policy_denied` (`PermissionError` / WinError 10013, transport stage `unknown`). The discovery caller records the boundary as `operator_asserted`; it does not claim OS-level provenance. The same calls from the approved Host network boundary returned 61 Gemini and 65 Cloudflare model entries. This separates local socket policy from earlier Host-process `provider_unavailable` generation observations; discovery success does not grant runtime qualification, and no inference or UNKNOWN replay was performed. Evidence: [`external-provider-access-diagnostic-20260924.json`](../spec/v2/evidence/external-provider-access-diagnostic-20260924.json).
- 2026-09-26 read-only model evidence refresh: the operator-asserted approved Host boundary returned 1,357 candidate model rows from 13 bindings, with one bounded Groq `HTTPError`; the restricted comparison returned only 8 Ollama rows and 13 bounded `URLError` observations. The candidate was not merged into canonical evidence. Existing admission remains 232 Gemini rows, 32 static-eligible, 5 runtime-unknown, and 0 runtime-eligible; no generation request or UNKNOWN replay was attempted. Evidence: [`model-catalog-r9-refresh-20260926.json`](../spec/v2/evidence/model-catalog-r9-refresh-20260926.json).
- Model discovery diagnostics now accept an explicit operator-asserted execution-boundary label and project only the existing bounded transport taxonomy, without forcing an observed transport stage when the adapter did not provide one. This improves classification of `10013` without changing network policy, routing, retry, failover, reconciliation, or admission authority.
- Phase 8 local-trial follow-up (`84aced6`): a fresh qwen3.5:9b Planner/Worker route exposed a real continuation-shape failure and a Windows absolute Git worktree permission failure. The existing bundle-clone fallback was widened for absolute `.git/worktrees/... Permission denied` paths (`3f11cbd`), and Host-derived Planner FailureSpec now gives the Critic exact continuation dependencies and `CODE_INTEGRATED` requirements. A later fresh bounded Planner attempt remained non-convergent, so Reviewer, integration, and dependent continuation were not reached. Evidence: [`phase8-local-planner-convergence-20260926.json`](../spec/v2/evidence/phase8-local-planner-convergence-20260926.json). `OLLAMA_LOCAL_E2E=PARTIAL_BLOCKED`; formal Phase 8 remains unchanged.
- A separate fresh local admission diagnostic confirmed Ollama `0.33.3`, installed `qwen3.5:9b`/`gemma4:12b`/`qwen3.5:4b`, and a bounded direct loopback chat smoke, while the dev_agent Planner route still projected `provider_unavailable` before Host validation. No remote generation, UNKNOWN replay, or third model was attempted. Evidence: [`ollama-local-admission-diagnostic-20260926.json`](../spec/v2/evidence/ollama-local-admission-diagnostic-20260926.json).
- 2026-09-26 local Planner convergence hardening: cold `ProviderFactory` → Ollama lifecycle preload now uses a fixed non-empty bounded probe and passed a real qwen3.5:9b schema-chat followed by unload with `keep_alive=10m`. Planning attempts retain Host-derived `ConcreteFailureSpec`/`RepairDirective` through Critic failure and terminal non-convergence, and recurrence fingerprints include the bounded spec digest. One fresh qwen Planner plus distinct Gemma Critic shadow reached the model boundary but still stopped at `model_output_invalid` before Host planning validation; no Worker, UNKNOWN replay, third model, Reviewer, integration, or dependent continuation occurred. Evidence: [`phase8-planner-concrete-failure-handoff-20260926.json`](../spec/v2/evidence/phase8-planner-concrete-failure-handoff-20260926.json). `OLLAMA_LOCAL_E2E=PARTIAL_BLOCKED`; formal Phase 8 remains unchanged.
- 2026-09-26 Issue #9 Worker contract/fallback slice (`b597e17`): the local minimal Worker schema is bound to exact manifest outbound paths; explicit embedded-newline line arrays receive deterministic Host canonicalization; unsupported output fields and malformed Worker JSON receive concrete repair directives; Phase 8 submission rejects a malformed two-Worker-plus-continuation shape before durable handoff; and one bounded qwen correction may rebind the latest failure to the configured Gemma fallback through existing immutable reassign seams. Focused changed-boundary coverage is `144 passed`; exact-head CI is green. A fresh qwen3.5:9b/Gemma local root stopped at `model_output_invalid` during Planner convergence before Worker dispatch, so Reviewer, integration, and dependent continuation remain unreached. No remote generation, UNKNOWN replay, or third model was used. Evidence: [`phase8-worker-contract-fallback-20260926.json`](../spec/v2/evidence/phase8-worker-contract-fallback-20260926.json). `OLLAMA_LOCAL_E2E=PARTIAL_BLOCKED`; formal Phase 8 remains unchanged.
- 2026-09-26 fresh local L1 Phase 8 composition (`0529d12`): the production-shaped Planner profile produced exactly two non-overlapping Worker objectives and one deterministic continuation objective. With qwen3.5:9b as Planner/Worker, Gemma4 available but unused as Critic/fallback, and operation state kept outside the target checkout, both Workers passed Host Verification and deterministic integration on their first attempts; the existing review boundary was reached, `CODE_INTEGRATED` continuation completed, and the root reached `COMPLETED` with zero Codex direct implementation, no UNKNOWN replay, and no remote or third-model use. The reviewer was not independently re-qualified as a distinct model in this trial, so this is non-Gate local evidence, not Phase 8 LIVE_ACTIVATION. Terminal local submission now unloads idle Ollama models through the existing lifecycle manager. Evidence: [`phase8-local-e2e-20260926.json`](../spec/v2/evidence/phase8-local-e2e-20260926.json). `OLLAMA_LOCAL_E2E=COMPLETED_NON_GATE`; formal Phase 8 remains unchanged.
- 2026-09-26 fresh local independent-Reviewer composition (`320616c`): a new qwen3.5:9b Planner/Worker root passed Host Verification and deterministic integration for both non-overlapping Workers; Gemma4:12b supplied distinct proposal-only Reviewer decisions (`APPROVE_INTEGRATION`) for both; `CODE_INTEGRATED` continuation completed and the root reached `COMPLETED` with zero Codex direct implementation. The public result boundary also completed after flattening lifecycle cleanup evidence, so cleanup diagnostics cannot invalidate a completed root through projection depth. This remains non-Gate L1 evidence: local models are not formal L2 admission evidence and Phase 8 LIVE_ACTIVATION remains `NOT_VERIFIED`. Evidence: [`phase8-local-independent-reviewer-20260926.json`](../spec/v2/evidence/phase8-local-independent-reviewer-20260926.json).
- 2026-09-26 failure-path lifecycle cleanup (`542bdc2`, implementation `13f48cc`): `Phase8ProductionSubmission.submit()` now unloads idle local model managers in a bounded `finally` path after both successful and failed execution, using explicit Planner/Worker/fallback/Reviewer inventories where supplied. Cleanup-boundary failure is covered explicitly: a raised cleanup exception is projected as bounded `cleanup_failure` diagnostics and cannot mask a completed result or an original execution exception. Focused coverage is `45 passed`; exact-head v2-core run `36240412724` and provider-smoke run `36240412688` both passed, and no new real-model root was replayed because the Worker convergence premise did not change. Evidence: [`phase8-local-lifecycle-cleanup-20260926.json`](../spec/v2/evidence/phase8-local-lifecycle-cleanup-20260926.json). Formal Phase 8 remains `PREPARATION_ONLY` / `LIVE_ACTIVATION=NOT_VERIFIED`.
- Latest read-only candidate diagnostic: 232 bounded Gemini rows, 32 static-eligible rows, 5 runtime-unknown rows, and 0 final runtime-eligible rows. The zero is a runtime-admission result for this snapshot, not an assertion that the model catalog is empty; no Provider request or UNKNOWN replay was performed. See [`model-candidate-diagnostic-20260923.json`](../spec/v2/evidence/model-candidate-diagnostic-20260923.json).
- Model-candidate diagnostic projection: the 2026-09-17 snapshot (1,289 stored rows) reported `static_eligible_count=127`, `runtime_unknown_count=7`, and final runtime `eligible_count=0`. The CLI exposes separate static-result and runtime-result counters, so runtime quota/health uncertainty is not misread as an empty catalog. The 2026-09-22 refresh is recorded separately below; neither observation grants routing admission. See [`model-candidate-runtime-projection-20260917.json`](../spec/v2/evidence/model-candidate-runtime-projection-20260917.json).
- Planner configured-pool composition: the 2026-09-15 `--configured-pool --expand-discovered-models` observation assembled four then-current no-charge L2 candidates from four Gemini project lanes (one `gemini-3.6-flash`, three `gemini-3.8-flash`) after existing evidence and admission filters. The Codex-launched sandbox attempt remains a bounded `local_network_policy_denied` transport observation; no alternate or retry was used. A normal Host-process run then selected `gemini:worker:free-3` / `gemini-3.6-flash`, decoded strict JSON, and passed Host validation; see [`planner-host-dispatch-d1-20260915.json`](../spec/v2/evidence/planner-host-dispatch-d1-20260915.json).
- Shared development pool composition: Planner and Reviewer Shadow now resolve explicit JSON/configured Provider pools through the same role-neutral Host boundary, while exact qualification, billing, capability, quota, health, and L2 admission remain downstream gates. Reviewer pool expansion remains proposal-only and does not grant review or integration authority. See [`devfarm-resource-pool-refactor-20260915.json`](../spec/v2/evidence/devfarm-resource-pool-refactor-20260915.json).
- D1 live Planner evidence: a real Free L2 request selected `gemini:worker:free-3` / `gemini-3.6-flash`, decoded strict JSON, built one `RootPlanningProposal`, and passed Host validation through the qualified pool. See [`planner-l2-live-d1-20260914.json`](../spec/v2/evidence/planner-l2-live-d1-20260914.json).
- D6 Reviewer Shadow evidence: a real Free L2 reviewer produced proposal-only `APPROVE_INTEGRATION` proposals from compact ReviewPackets for two distinct D2 Task/attempt samples. Both agreed with the durable Codex decision, used grounded evidence, and never wrote decision/integration state. Evidence is recorded in [`reviewer-shadow-20260914.json`](../spec/v2/evidence/reviewer-shadow-20260914.json) and [`reviewer-shadow-20260914-02.json`](../spec/v2/evidence/reviewer-shadow-20260914-02.json).
- D2 live development evidence: that proposal passed `DevelopmentPlanningBridge`, created a Commander Plan, delegated a narrow child to `gemini:worker` / `gemini-3.5-flash-lite`, passed independent Host Verification, received durable Codex `APPROVE_INTEGRATION`, and was integrated by the deterministic Host helper. The target child had zero Codex direct implementation. See [`planner-to-worker-e2e-20260914.json`](../spec/v2/evidence/planner-to-worker-e2e-20260914.json).
- Production-code Worker success: after the earlier bounded Cloudflare/OpenRouter failures remained unreplayed, the newly qualified `gemini:worker:free-3` / `gemini-3.5-flash-lite` lane produced a real `scripts/` implementation patch. Host Verification passed with an independent trusted test target, Codex recorded `APPROVE_INTEGRATION`, and the Host helper integrated it with zero Codex direct implementation. See [`d2-production-worker-integration-20260916.json`](../spec/v2/evidence/d2-production-worker-integration-20260916.json). The earlier failures remain diagnostic evidence only in [`d2-production-worker-output-contract-blocker-20260915.json`](../spec/v2/evidence/d2-production-worker-output-contract-blocker-20260915.json).
- Production-code Worker subgate: two additional live Gemini Free Worker integrations changed `src/dev_agent/resources/model_candidates.py` and `src/dev_agent/providers/normalize.py`. The first run dispatched two parallel production tasks; one integrated immediately and the other completed bounded Host/Codex rework in a separate follow-up plan. Both integrated tasks have independent Host Verification, durable approval, and zero Codex direct implementation. This verifies the production Worker subgate, not the complete live Stage 5 multi-role activation. See [`phase8-live-production-worker-integration-20260916.json`](../spec/v2/evidence/phase8-live-production-worker-integration-20260916.json).
- Production-source Worker slice: a new source-only live plan integrated `src/dev_agent/resources/model_evidence_builder.py`, `src/dev_agent/providers/model_discovery.py`, and `scripts/diagnose_model_candidates.py` through independent Host Verification and durable Codex review, with one bounded contract-shape rework and zero Codex direct implementation. This is additional productive Worker evidence, not the complete single-root live Stage 5 gate. See [`phase8-live-production-source-contract-r18-20260916.json`](../spec/v2/evidence/phase8-live-production-source-contract-r18-20260916.json).
- D9 bounded production diagnostic attempt: a fresh Worker plan targeted the real omission of `runtime` and `gate_reason` in normal model-candidate table output. The first Gemini attempt was blocked before Provider result by `local_network_policy_denied`; two bounded Gemini format corrections were rejected for an extra blank line at EOF; a same-tier Cloudflare attempt returned invalid JSON. No Worker patch reached Host Verification. After the bounded attempts, Host/Codex applied only the proposed two-file projection/test change as a normal maintenance fallback, with focused and full regression passing. This is not Worker-originated D9 repair evidence and does not consume approval or close D9. See [`d9-diagnostic-runtime-columns-attempts-20260916.json`](../spec/v2/evidence/d9-diagnostic-runtime-columns-attempts-20260916.json).
- Fresh Planner availability observation: the configured pool exposed four qualified L2 resources, but the bounded Host-process request exhausted three attempted resources with confirmed `provider_unavailable` results. No same-binding retry, UNKNOWN failover, or automatic L1 downgrade occurred, and no valid proposal was returned. See [`planner-pool-exhaustion-20260916.json`](../spec/v2/evidence/planner-pool-exhaustion-20260916.json).
- Subsequent bounded Planner observation was rejected at the Host dispatch boundary with `local_network_policy_denied` before a Provider result was observed. It was not retried and is tracked separately from model/provider capability failures. See [`planner-host-network-denial-20260916.json`](../spec/v2/evidence/planner-host-network-denial-20260916.json).
- A later single-resource Host observation reached the explicitly pinned Gemini resource but returned confirmed `provider_unavailable`, producing bounded `pool_exhausted`. This separates Provider availability from the preceding local network-policy denial; no retry, UNKNOWN replay, or L1 downgrade occurred. See [`planner-pinned-provider-unavailable-20260916.json`](../spec/v2/evidence/planner-pinned-provider-unavailable-20260916.json).
- Phase 8 fresh Planner follow-up: a bounded Host-process request to the qualified no-charge `gemini:worker:free-3` lane recorded two distinct same-tier outcomes without raw response retention. `gemini-3.6-flash` returned `model_output_invalid` before proposal acceptance; one reassigned `gemini-3.8-flash` attempt returned confirmed `provider_unavailable` and bounded `pool_exhausted`. No same-model retry, UNKNOWN replay, L1 downgrade, or Host validation was performed, and Phase 8 LIVE_ACTIVATION remains `NOT_VERIFIED`. See [`phase8-live-planner-invalid-json-20260916.json`](../spec/v2/evidence/phase8-live-planner-invalid-json-20260916.json) and [`phase8-live-planner-alternate-unavailable-20260916.json`](../spec/v2/evidence/phase8-live-planner-alternate-unavailable-20260916.json).
- An explicit `gemini:core` / `gemini-3.8-flash` Planner request was rejected before Provider I/O with bounded `no_route`: the current Host admission composition did not expose that lane as eligible. No unqualified fallback, retry, or L1 downgrade occurred. See [`planner-core-no-route-20260916.json`](../spec/v2/evidence/planner-core-no-route-20260916.json).
- A fresh Phase 8 Planner observation through the Host-process boundary was also stopped before Provider I/O by conservative `no_route`: the configured discovered pool had no eligible L2 route while unknown quota remained disallowed and no explicit opt-in was supplied. No quota/billing bypass, retry, fallback, or Gate promotion occurred. See [`phase8-planner-conservative-admission-20260916.json`](../spec/v2/evidence/phase8-planner-conservative-admission-20260916.json).
- A subsequent one-shot Planner observation used the accepted bounded UNKNOWN-quota operating policy (`allow_unknown_quota=true`) with the Host-process boundary, but the Host runtime returned `transport_unclassified` with `reconciliation_required=true` before a proposal was returned. No retry, failover, L1 downgrade, or Gate promotion was performed; this remains transport/reconciliation evidence rather than AR1 or Phase 8 success. See [`phase8-planner-unknown-quota-transport-20260917.json`](../spec/v2/evidence/phase8-planner-unknown-quota-transport-20260917.json).
- A later redacted, proposal-only L2 Planner probe reached a provider response but returned invalid JSON. The CLI initially exposed only `PlanningAdapterError`; `b3630a2` now classifies response-contract failures as `model_output_invalid` with `invalid_json`/`invalid_proposal` projection and no reconciliation requirement, while `19b7770` retains the fresh `parent_task_id` on bounded failure output for future correlation. No internal repository path, source payload, credential, raw response, retry, failover, or Gate promotion was used. This is a concrete model-output observation, not AR1 recovery or Phase 8 activation evidence. See [`phase8-planner-redacted-model-output-20260917.json`](../spec/v2/evidence/phase8-planner-redacted-model-output-20260917.json).
- Planner response correlation: `62a9a81` binds response-contract failures, including invalid JSON, invalid proposal, wrong parent, and child-limit violations, to the exact fresh Provider `request_id` and projects only validated UUID/observation metadata. `63ecba2` removes raw Provider/transport exception messages from blocked Planner Shadow output and keeps only bounded error/transport fields. Raw response text, credentials, source payload, retry, failover, and validation authority remain excluded. This is diagnostic hardening, not a live Planner proposal, AR1 recovery, or Phase 8 activation. See [`planner-response-correlation-20260917.json`](../spec/v2/evidence/planner-response-correlation-20260917.json) and [`planner-shadow-bounded-error-projection-20260917.json`](../spec/v2/evidence/planner-shadow-bounded-error-projection-20260917.json).
- Planner transport correlation: `03e798a` binds caught `ProviderError` transport failures and bounded pool-exhaustion projections to the exact fresh UUID `request_id`, while preserving the existing reconciliation/no-blind-retry semantics. This improves later diagnosis only; it does not replay the prior UNKNOWN operation, change failover authority, or claim a live Planner proposal. See [`planner-transport-request-correlation-20260917.json`](../spec/v2/evidence/planner-transport-request-correlation-20260917.json).
- Planner Shadow unexpected-failure redaction: `73473ef` removes raw exception text from the final unexpected-error fallback and emits only a bounded category/type/identity projection with `reconciliation_required=true`. This is conservative because the fallback cannot prove whether a Provider boundary was crossed; no request is retried or replayed. See [`planner-shadow-unexpected-failure-redaction-20260917.json`](../spec/v2/evidence/planner-shadow-unexpected-failure-redaction-20260917.json).
- Planner response-contract classification: `e66f3e3` carries `invalid_json` and `invalid_proposal` as structured adapter metadata instead of inferring them from exception wording. The bounded request correlation, raw-detail redaction, proposal-only boundary, and no-replay semantics remain unchanged. See [`planner-response-contract-structured-classification-20260917.json`](../spec/v2/evidence/planner-response-contract-structured-classification-20260917.json).
- Independent Planner response correction: `7b736b8` connects the bounded proposal-only Critic path for an observed `invalid_json`/`invalid_proposal` response-contract failure to an explicitly admitted, distinct L1 Provider pool. The Critic emits only a corrected proposal and returns it to the existing Host `RootPlanningValidator`; successful Planner requests do not invoke it, while transport/quota/security/UNKNOWN failures do not enter this path. The CLI exposes explicit non-secret Critic pool inputs and rejects exact Planner/Critic identity overlap. No Task, approval, Git, retry, failover, or Gate authority changed. Evidence: [`planner-independent-critic-contract-20260917.json`](../spec/v2/evidence/planner-independent-critic-contract-20260917.json).
- Planner Critic failure correlation: `7000102` retains the Critic's own fresh `request_id` for bounded Provider and response-contract failures, and the Planner Shadow projection emits only that validated identity. Raw response/exception text and credentials remain excluded; retry, failover, UNKNOWN replay, and Gate semantics are unchanged. Evidence: [`planner-critic-failure-correlation-20260917.json`](../spec/v2/evidence/planner-critic-failure-correlation-20260917.json).
- Planner Critic public boundary: `fafd41b` exposes the existing Critic adapter, schema, errors, and composition helper through the existing lazy `src.dev_agent.intelligence` package boundary without eager pipeline imports or authority changes. Evidence: [`planner-critic-public-boundary-20260917.json`](../spec/v2/evidence/planner-critic-public-boundary-20260917.json).
- Planner Critic CLI failure projection: `5a778d7` binds `PlanningCriticAdapterError` in the Planner Shadow CLI so a bounded Critic response-contract failure is emitted as safe `model_output_invalid` JSON with only its validated fresh request UUID, instead of falling into an unbound-exception fallback. No provider response/exception detail, replay, reconciliation, task mutation, or Gate change was introduced. Evidence: [`planner-critic-cli-failure-projection-20260917.json`](../spec/v2/evidence/planner-critic-cli-failure-projection-20260917.json).
- Planner Critic invocation observability: `e84ed8d` projects whether the separately admitted proposal-only Critic was configured and actually invoked, its fresh UUID, and bounded dispatch outcomes. The adapter resets stale correlation before each correction; successful Planner requests still skip the Critic. No raw Provider data, credentials, retry, failover, replay, authority, or Gate transition was added. Evidence: [`planner-critic-observation-projection-20260917.json`](../spec/v2/evidence/planner-critic-observation-projection-20260917.json).
- Planner Critic failure observation: `5cb658a` projects a normalized `configured`/`invoked` flag, a validated fresh Critic request UUID when invoked, and bounded dispatch audits on failure paths as well as success paths; `03491b9` covers the actual `run_shadow` transport-failure path with a regression. Provider/exception detail is excluded; transport, quota, security, and UNKNOWN paths remain outside response-contract correction with no retry or replay. This is diagnostic observability only and does not claim live Planner correction, AR1, or Phase 8 activation. Evidence: [`planner-critic-failure-observation-20260917.json`](../spec/v2/evidence/planner-critic-failure-observation-20260917.json).
- Phase 8 alternate Planner availability: two fresh Host-process L2 probes using the separately qualified `gemini:worker:free-4` and `gemini:worker:free-5` lanes were admitted under bounded UNKNOWN-quota policy but both returned confirmed `provider_unavailable` before a Planner response. The configured independent Critic was therefore not invoked. No same-binding retry, prior UNKNOWN replay, L1 downgrade, or Gate transition occurred. Evidence: [`phase8-planner-alternate-provider-unavailable-20260917.json`](../spec/v2/evidence/phase8-planner-alternate-provider-unavailable-20260917.json).
- R9 fresh Planner follow-up: after correcting the configured-pool model mismatch and separating the L2 Planner from the independent Cloudflare L1 Critic, two new Host-process requests were admitted under the bounded UNKNOWN-quota policy. `gemini:worker:free-3` returned `provider_unavailable` for both `gemini-3.6-flash` and the one-axis alternate `gemini-3.8-flash`, before a response or Host proposal validation; the Critic was not invoked. No prior UNKNOWN operation, same binding/model, L1 downgrade, unqualified route, or Gate was replayed/promoted. This is a confirmed external availability blocker and does not close AR1 or Phase 8. Evidence: [`phase8-planner-fresh-provider-unavailable-20260917.json`](../spec/v2/evidence/phase8-planner-fresh-provider-unavailable-20260917.json).
- Fresh Planner/Critic live route observation: a new Host-process L2 Planner request used a distinct qualified Cloudflare L1 Critic pool and passed bounded UNKNOWN-quota admission, but the concrete Planner route stopped at `provider_decode` with `reconciliation_required=true`. Because this was not an observed `invalid_json`/`invalid_proposal` response-contract failure, the Critic was not invoked; no replay, failover, L1 downgrade, or Phase 8 promotion occurred. Evidence: [`planner-critic-live-probe-20260917.json`](../spec/v2/evidence/planner-critic-live-probe-20260917.json).
  - Production diagnostic normalization: the real `scripts/diagnose_model_candidates.py` task was attempted through qualified Gemini and Cloudflare Free Worker lanes; both were rejected by the Host outbound boundary as `local_network_policy_denied` before a Provider result. The bounded Codex fallback removed one unreachable duplicate branch, with no admission or routing change; focused/full regression, architecture, compileall, and exact-head CI passed. This is not Worker-originated evidence and does not promote Phase 8 LIVE_ACTIVATION. See [`phase8-diagnostic-transport-failover-20260916.json`](../spec/v2/evidence/phase8-diagnostic-transport-failover-20260916.json).
- Compression boundary: normal `OneCycleDevelopmentLoop` composition lazily builds `HttpCompressionService` from explicit environment credentials or the fixed Windows Credential Manager entry `kinotch-api` / `compression`; `keyring` import, secret lookup, and network I/O remain outside module import. `compress_handoff_payload()` keeps Control out of the request, applies the 3,000 Unicode code-point threshold to Payload after reference-first handling, preserves provenance/digests, separates the 1,000,000 structural limit from the 200,000 provider-safe limit, and has bounded fallback or fail-closed behavior.
- Compression live smoke (2026-09-16): permitted Host execution retrieved a non-empty 64-character Credential Manager value and constructed the fixed request, but the deployed Gateway returned `403 authentication_failure/http_forbidden`. No raw credential, request body, or response body was retained; the result remains `NOT_VERIFIED`, and the evidence does not attribute the failure to downstream Gemini key pickup. See [`compression-service-smoke-20260916.json`](../spec/v2/evidence/compression-service-smoke-20260916.json).
- Local Operation runtime coordinator: `RuntimeCoordinator` is a thin foreground process boundary that attaches a durable `agent/operation-runtime` peer, fences generations with heartbeat, prepares the existing Operation runtime once, and delegates each cycle to the existing maintenance/queue/WorkerRunner path. It exposes bounded `health`, `once`, and `serve` CLI modes; waiting/reconciliation wake, Task ownership, Provider routing, and retry semantics remain owned by existing Operation components. Local two-cycle fake-provider smoke, restart persistence, idle behavior, and stale-generation fencing are verified. OS startup, Task Scheduler registration, and deployed Guardian liveness remain deferred. Evidence: [`operation-runtime-coordinator-local-20260917.json`](../spec/v2/evidence/operation-runtime-coordinator-local-20260917.json).
- Local Ollama convergence: `qwen3.5:9b` is the primary L1 local-trial model and `gemma4:12b` is the only bounded fallback; `qwen3.5:4b` remains installed/history-only and is not automatically selected. The Host converts deterministic format failures into secret-free concrete `FailureSpec` and `RepairDirective` objects, preserves correction state across fresh attempts, and distinguishes provider/reconciliation failures from model-output repair. Fresh local Planner shadow roots validated through the existing Host validator, but a Worker task repeated invalid JSON on qwen after one concrete correction and then failed once on Gemma. No patch reached Host Verification or integration; formal Phase 8 remains unchanged. Evidence: [`ollama-local-concrete-convergence-20260923.json`](../spec/v2/evidence/ollama-local-concrete-convergence-20260923.json).
- R10-PREP tiny-root observation: a fresh qwen3.5:9b Planner proposal passed Host validation and produced two non-overlapping child concepts. On a separate tiny production-source Worker task, Qwen progressed from invalid JSON to embedded-newline output, then regressed to the same invalid-JSON signature; one fresh gemma4:12b fallback emitted extra JSON data. No patch, Host Verification, Reviewer, integration, or dependent release occurred, and both models were unloaded afterward. Evidence: [`ollama-local-r10-tiny-worker-20260923.json`](../spec/v2/evidence/ollama-local-r10-tiny-worker-20260923.json). This remains weak-model convergence preparation, not formal R10.
- Local weak-model convergence handoff is now hardened: the latest deterministic FailureSpec/RepairDirective is rebound into every model-failure fallback handoff, bounded A→B→A cycles are not counted as progress, and Ollama Worker output is reduced to Host-validated `file_replacements` plus optional notes. Structured validator errors remain additive and string validators retain compatibility fallback. Evidence: [`ollama-local-convergence-rebind-20260923.json`](../spec/v2/evidence/ollama-local-convergence-rebind-20260923.json).
- Issue #9 Worker contract/preflight slice (`5fd89a1`): local Ollama uses the bounded `minimal_file_replacement` proposal contract by default, while legacy full-result manifests remain compatible and remote manifests require explicit opt-in for the minimal mode. Deterministic Host preflight rejects unsupported fields, malformed JSON, invalid replacement shape/path, embedded line breaks, secret candidates, and invalid patches with bounded failure metadata; only allowlisted transport formatting is canonicalized. Provider transport/UNKNOWN/reconciliation failures stay outside model-output repair, and Host Verification remains the acceptance boundary. Evidence: [`devfarm-worker-contract-preflight-20260926.json`](../spec/v2/evidence/devfarm-worker-contract-preflight-20260926.json). This is non-Gate local evidence; Phase 8 LIVE_ACTIVATION remains `NOT_VERIFIED`.
- Bounded convergence R0–R6 is implemented as Host-owned metadata/fingerprint, Validation Ladder V0–V6, finite progress/stuck assessment, Planner correction, Worker refinement, and Reviewer rework contracts. R7/R8 additionally project validated convergence metadata through Operation status, keep reconciliation-waiting work durable while unrelated ready work continues, and reapply a Phase 8 task proposal idempotently across RuntimeCoordinator restart without duplicate task/attempt dispatch. This is local deterministic evidence only; live AR1 and Phase 8 LIVE_ACTIVATION remain open. Evidence: [`bounded-convergence-runtime-r7-r8-20260917.json`](../spec/v2/evidence/bounded-convergence-runtime-r7-r8-20260917.json).
- Planner Shadow pre-provider diagnostics: `2cb6639` projects route/admission/resource-pool composition failures as bounded `blocked_local` results with `reconciliation_required=false`, omitting raw exception detail. Provider transport classification, failover, quota, UNKNOWN replay, and Gate semantics are unchanged; this is R9 diagnostic evidence only. Evidence: [`planner-shadow-local-admission-diagnostics-20260917.json`](../spec/v2/evidence/planner-shadow-local-admission-diagnostics-20260917.json).
- Planner Shadow bounded convergence wiring: `416ce96` connects the existing R3 finite convergence composition to the CLI when an independently admitted L1 Critic pool is configured. A valid Planner response records `FAST_PATH` with zero Critic requests; an observed response-contract failure uses one fresh proposal-only Critic action and returns through `RootPlanningValidator`, with bounded attempts/refinement metadata projected. Transport, quota, security, authority, UNKNOWN/reconciliation, retry/failover, and Gate semantics remain unchanged. This is local composition evidence, not live AR1 or Phase 8 activation. Evidence: [`planner-shadow-bounded-convergence-20260917.json`](../spec/v2/evidence/planner-shadow-bounded-convergence-20260917.json).
- Local runtime idle liveness: `maintenance_tick()` now refreshes only an existing available, healthy/degraded, no-quota deterministic `fake` resource at a bounded 60-second cadence. This prevents a long-lived no-network Coordinator from turning a harmless later local Task into `no_route` after the observation TTL; real Provider liveness, quota, circuit, and UNKNOWN/reconciliation semantics are unchanged. The running Coordinator completed Task `0b56901f-6aa2-43be-848b-9afcded22688` in one claim after idle, with no external network request. Evidence: [`operation-runtime-local-liveness-refresh-20260917.json`](../spec/v2/evidence/operation-runtime-local-liveness-refresh-20260917.json).
- Local runtime pinned restart: after the existing durable Operation stop boundary closed generation 2, a single generation 3 Coordinator was started with the full implementation revision `babbab610f345510fca57df828d20969c9480355`. It remained READY and completed Task `9ff15801-7cc5-4992-a814-54f7cae0d3ec` in one claim/attempt through the deterministic fake path, with no duplicate generation or external request. This remains local foreground evidence; OS startup and deployed Guardian recovery are deferred. Evidence: [`operation-runtime-pinned-restart-20260917.json`](../spec/v2/evidence/operation-runtime-pinned-restart-20260917.json).
- Local runtime live idle-to-work/restart: generation 3 (PID `16008`) accepted a newly submitted durable fake Task `d90c61ef-2107-4413-a596-f12c6a041eb3` after idle and completed it in one claim/attempt with no external request. A durable stop then closed it, and generation 4 (PID `43708`) restarted READY with the existing task state preserved and no duplicate generation. This remains local foreground evidence, not OS startup or deployed Guardian recovery. Evidence: [`operation-runtime-live-idle-restart-20260917.json`](../spec/v2/evidence/operation-runtime-live-idle-restart-20260917.json).
- MCP boundary: `McpRuntimeAdapter` and development-only `SupervisorMcpBinding` delegate bounded operations to existing Supervisor authority. Connected operations are `status`, `artifact_summary`, `run`, `resume`, `review`, `rework`, and `integrate`. Wire transport and Planner proposal/apply authority remain unconnected. See [`mcp-runtime-adapter-20260914.json`](../spec/v2/evidence/mcp-runtime-adapter-20260914.json).
- D7 bounded candidate boundary: `CodexLessPolicy` and the Supervisor read-only `codexless` CLI evaluate distinct clean Shadow evidence, Worker ownership, low/normal Task classification, scope/protected paths, independent Host Verification, trust/approval, and ReviewPacket grounding. A passing result is only a `CANDIDATE`; it does not grant Reviewer, official-branch, push, merge, Gate, or unconditional integration authority.
- D7 bounded candidate boundary: `CodexLessPolicy` now recognizes bounded production classes (`bounded_bugfix`, `small_helper`, `cli_adapter`, `data_model`) in addition to the existing known classes, but only after the same D6 shadow, Worker ownership, path, risk, sensitivity, Host Verification, trust, approval, and ReviewPacket gates. The result remains candidate-only; this allowlist change is not live production Worker evidence. See [`d7-bounded-production-task-admission-20260915.json`](../spec/v2/evidence/d7-bounded-production-task-admission-20260915.json).
- D7 live candidate evidence: a real Free L1 Worker changed one bounded public documentation file, independent Host Verification passed, and a real Free L2 Reviewer produced a proposal-only `APPROVE_INTEGRATION` without a Codex decision. The Supervisor `codexless` policy returned `CANDIDATE`; no official-branch integration or auto-merge was performed. See [`d7-codexless-candidate-20260914.json`](../spec/v2/evidence/d7-codexless-candidate-20260914.json).
- D8 Host composition: `scripts/devfarm_self_improvement.py` reads a public Supervisor plan/ReviewPacket boundary and composes `observe → diagnose → plan` into immutable bounded artifacts under `.devfarm/self-improvement/`. The records remain evidence-grounded and proposal-only; no model call, automatic dispatch, Task mutation, repair, approval, or integration is connected. See [`d8-self-improvement-composition-20260914.json`](../spec/v2/evidence/d8-self-improvement-composition-20260914.json).
- D9 candidate boundary: `RepairPolicy` accepts only an F2 `PROPOSAL_ONLY` plan plus bounded Host evidence with independent verification, known external outcome, attempt-scoped trust/approval, safe paths, and a rollback reference. `RepairExecutionPolicy` adds a non-mutating preflight that binds the candidate, verified attempt, durable review reference, target, and exact approval arguments. The public `build_repair_candidate()` materializer rechecks the current Supervisor plan/ReviewPacket and validated manifest before delegating to that policy. Prior proposal-only and temporary-Git records remain historical boundary evidence; the real local dogfood execution is recorded separately below.
- D9 Dogfood real repair: one real bounded production diagnostic issue was observed, planned through F0/F1/F2 proposal-only artifacts, implemented by a qualified Free L1 Worker, independently Host-verified, reviewed by Codex, approved through the existing durable exact binding, integrated by the existing Host helper, promoted through a pinned local runtime, health-checked, and rolled back to the known-good revision. Worker-owned task count was 1 and Codex direct implementation count was 0. `D9_DOGFOOD=VERIFIED`; the separate production-deployment track remains deferred. Evidence: [`d9-dogfood-real-repair-20260916.json`](../spec/v2/evidence/d9-dogfood-real-repair-20260916.json).
- D9 production-deployment readiness remains `NOT_READY`/`DEFERRED_NOT_READY`: OS Guardian registration, deployed crash/reboot recovery, and deployed rolling/rollback are not evidenced and remain outside the dogfood exit Gate. The earlier non-mutating review [`d9-real-mutation-readiness-review-20260916-02.json`](../spec/v2/evidence/d9-real-mutation-readiness-review-20260916-02.json) is retained as historical evidence for that separate track.
- Numbered work coordination: `WorkAddress` provides a bounded mixed numeric/uppercase address projection while UUID task identity, dependency, ownership, and lease remain authoritative. `ResumeCapsule` now persists the active position, next action, owned paths, artifact references, and bounded LIFO interrupt stack; old capsules without the new stack remain readable. NOTE/PARALLEL/INTERRUPT/CANCEL classification is explicit and ambiguous input is non-interrupting. See [`coordination-work-egress-foundation-20260914.json`](../spec/v2/evidence/coordination-work-egress-foundation-20260914.json).
- Phase 8 multi-role foundation/runtime projection: bounded data-only `RoleManifest`, existing-peer-backed `RoleInstance`, task-profile admission, non-overlapping role assignments, and Commander role metadata are implemented without creating a scheduler, state store, provider selector, or authority. A deterministic temporary-Git composition ran two independent Implementer instances concurrently through existing Commander/Orchestrator dispatch, independent Host Verification, proposal-only review, deterministic integration, and `CODE_INTEGRATED` dependent release with zero Codex direct implementation. This is local deterministic evidence only; live multi-role Provider execution and Phase 8 activation remain unverified. See [`phase8-multirole-runtime-20260916.json`](../spec/v2/evidence/phase8-multirole-runtime-20260916.json).
- Phase 8 role projection input boundary: non-sequence assignment input now fails closed before iteration; the change did not alter ownership, lease, parallel dispatch, verification, review, integration, or dependency semantics. The micro-fix was kept Codex-owned for `delegation_overhead`, with no Worker task claimed. See [`phase8-multirole-input-validation-20260916.json`](../spec/v2/evidence/phase8-multirole-input-validation-20260916.json).
- Stage 5 live activation boundary: the earlier Gemini/Cloudflare/OpenRouter failures remain diagnostic evidence and were not blindly replayed. Later bounded live Gemini dispatches integrated two distinct production-code changes with zero Codex direct implementation, including one parallel two-task run and a bounded rework chain. The complete single-root Planner → two live Implementers → independent Reviewer → dependent continuation sequence is still not evidenced, so live Stage 5 remains `NOT_VERIFIED`. See [`phase8-multirole-live-attempts-20260916.json`](../spec/v2/evidence/phase8-multirole-live-attempts-20260916.json) and [`phase8-live-production-worker-integration-20260916.json`](../spec/v2/evidence/phase8-live-production-worker-integration-20260916.json).
- Phase 8 r15 fresh-root partial run: two non-overlapping production-source Worker tasks were independently Host-verified, Codex-reviewed, and Host-integrated with one bounded Worker rework; the dependent continuation was also recorded as integrated, with zero Codex direct implementation for Worker tasks. The live Planner was blocked before Provider I/O because no safe route existed without unknown-quota admission, and the independent Free L2 Reviewer Shadow was not run. The result remains `PARTIAL_NOT_LIVE_ACTIVATION`; no Phase 8 Gate was promoted. See [`phase8-live-multirole-r15-20260916.json`](../spec/v2/evidence/phase8-live-multirole-r15-20260916.json).
- Gate separation: `D9_DOGFOOD=VERIFIED` after the bounded local repair/health/rollback evidence, while `D9_PRODUCTION_DEPLOYMENT=DEFERRED_NOT_READY` remains independent because OS Guardian/Task Scheduler and deployed recovery are explicitly deferred. Phase 8 remains `PREPARATION_ONLY`; deterministic local multi-role evidence is not live activation, and live activation additionally requires the verified dogfood Gate. The reporting boundary is recorded in [`d9-gate-separation-20260916.json`](../spec/v2/evidence/d9-gate-separation-20260916.json), with the completed trial in [`d9-dogfood-real-repair-20260916.json`](../spec/v2/evidence/d9-dogfood-real-repair-20260916.json).
- Host egress boundary: a per-dispatch `EgressManifest` is built from an explicit standing low-risk grant, exact base-revision bytes, path/symlink/protected-path checks, bounded content scanning, sensitivity, size, UTF-8, and SHA-256. Only `ALLOW` reaches the existing Worker provider boundary; `REVIEW`/`DENY` remain Host outcomes and no secret/raw source content is recorded. The Worker prompt receives only a bounded transfer authorization projection.
- Autonomy path policy projection: `classify_path()` now exposes the central `HARD_DENY`, `AUTHORITY_SENSITIVE`, and `NORMAL_REPO` classes for future separation of editability from adoption authority. The legacy `is_protected_path()` remains conservative for both non-normal classes, so this projection does not grant Worker ownership, egress, integration, or approval authority. Windows absolute/drive paths are also fail-closed at this boundary. See [`autonomy-path-classification-20260916.json`](../spec/v2/evidence/autonomy-path-classification-20260916.json).
- Egress path provenance: each `EgressFileEntry` recomputes and records the central path class in its bounded manifest metadata; tampered class values fail closed, while ALLOW/REVIEW/DENY and protected-path behavior remain unchanged. See [`egress-path-classification-20260916.json`](../spec/v2/evidence/egress-path-classification-20260916.json).
- Host path normalization: coordination-owned relative paths, development manifest paths, Host test command targets, and independent Host Verification targets now reject Windows drive/absolute forms consistently before filesystem resolution. This is input hardening only; it does not broaden egress, Worker ownership, approval, integration, or Guardian authority. See [`host-windows-path-boundary-20260916.json`](../spec/v2/evidence/host-windows-path-boundary-20260916.json).
- Process Coordination / Guardian execution: `ControlRequest` is durably stored and delivered through the existing mailbox; `GuardianPolicy` performs deterministic generation/lease/policy evaluation; and `GuardianActionService` records generation-fenced action intent with bounded idempotent transitions (`PENDING`, `EXECUTING`, `COMPLETED`, `REJECTED`, `UNKNOWN`). The existing static-profile Guardian executor now has local evidence for process START/STOP/RESTART, graceful drain/checkpoint, revision-pinned release materialization, rolling replacement, and bounded last-known-good rollback composition. UNKNOWN process outcomes remain reconciliation-required and are never blindly replayed. See [`guardian-fault-drill-20260915.json`](../spec/v2/evidence/guardian-fault-drill-20260915.json).
- Lease freshness boundary: `PeerRecord.is_live()` is the shared status-plus-strict-lease predicate used by Guardian sender/target evaluation and Process Coordination current-peer/snapshot checks. Expired READY peers are denied immediately without requiring maintenance expiry, and exact `lease_until == now` is treated as expired. See [`coordination-live-peer-boundary-refactor-20260915.json`](../spec/v2/evidence/coordination-live-peer-boundary-refactor-20260915.json).
- Durable Commander plan state: persistence, optimistic CAS locking, dependency readiness projection, and bounded result recording now live in `scripts.devfarm_plan_state`. Integration, Supervisor, resume, and CLI consumers use this explicit boundary; `scripts.devfarm_commander` retains compatibility exports. Ownership, Host integration, UNKNOWN/reconciliation, and D9 authority are unchanged. See [`devfarm-plan-state-refactor-20260915.json`](../spec/v2/evidence/devfarm-plan-state-refactor-20260915.json).
- Standard Worker, Supervisor, and Commander host-process entrypoints now use the shared `route_through_host()` composition. In-process behavior is unchanged; provider selection/admission, Egress, failover, and UNKNOWN/reconciliation remain Host-owned. See [`devfarm-host-composition-refactor-20260915.json`](../spec/v2/evidence/devfarm-host-composition-refactor-20260915.json).
- Guardian real local execution: the existing static-profile executor has also started and stopped a real bounded local subprocess through `GuardianProcessService`, with both durable action records completing and no process output retained. This strengthens G1 local evidence only; it does not establish OS/deployed Guardian operation. See [`guardian-real-local-process-20260915.json`](../spec/v2/evidence/guardian-real-local-process-20260915.json).
- Guardian process ownership: a real bounded Guardian subprocess launched a managed child through `WindowsJobObjectOwnership`; after Guardian termination the child PID was absent and no orphan completion marker appeared. This verifies the local Windows `KILL_ON_JOB_CLOSE` ownership boundary, not OS registration or deployed crash recovery. See [`guardian-job-object-20260915.json`](../spec/v2/evidence/guardian-job-object-20260915.json).
- Adaptive refinement boundary: Host-side worker-failure classification is closed and maps format, semantic, provider, capability, security, and UNKNOWN outcomes to the existing bounded `FailureClass` policy without substring guessing or failover of ambiguous effects. The proposal-only L1 Critic receives an allowlisted ReviewPacket through a public Host composition and cannot decide, reassign, integrate, or mutate source. Verified Worker usage now preserves bounded `refinement_round` and `reasoning_effort` observations; no new live Worker dispatch was claimed in this slice.
- Adaptive Refinement production slice: a Free L1 Worker changed the production classifier boundary in `scripts/devfarm_refinement.py` so the observed `contract_shape_regression` maps to the existing `SEMANTIC_TEST` class. Host Verification passed independently, Codex review remained review-only, and deterministic Host integration completed with zero Codex direct implementation. This is a bounded production implementation slice, not a D9 real-repair cycle; approval consumption, runtime promotion, and rollback remain untouched. See [`adaptive-refinement-production-classifier-20260916.json`](../spec/v2/evidence/adaptive-refinement-production-classifier-20260916.json).
- Adaptive refinement / Guardian hardening: `scripts/devfarm_refinement.py::plan_refinement()` now exposes the category-to-policy composition without creating a retry loop, and `SubprocessProcessRuntime` bounds cleanup when a Popen result cannot be represented by a valid process handle. Focused and full evidence is recorded in [`adaptive-refinement-guardian-hardening-20260915.json`](../spec/v2/evidence/adaptive-refinement-guardian-hardening-20260915.json).
- Adaptive refinement candidate pool: `RefinementContext` now carries a bounded Host-ranked `alternate_binding_ids` sequence while retaining the legacy single-binding field. The existing policy consumes only one candidate per plan, so same-tier model diversity is available without adding a retry loop, provider selection authority, or automatic L1/L2 downgrade. See [`devfarm-git-refinement-refactor-20260915.json`](../spec/v2/evidence/devfarm-git-refinement-refactor-20260915.json).
- Shared DevFarm Git process boundary: Worker, Codex backend, and deterministic Host integration now share `scripts.devfarm_repository.git_process`/`git_bytes` for safe-directory setup, bounded byte input, decoded diagnostics, and binary Git output. Compatibility wrappers remain at existing local seams; no task, approval, Egress, verification, or integration authority moved. See [`devfarm-git-refinement-refactor-20260915.json`](../spec/v2/evidence/devfarm-git-refinement-refactor-20260915.json).
- DevFarm responsibility refactor: shared Worker verification/artifact services and Reviewer/Planner Resource Pool composition are now used by their consumers; compatibility aliases remain only at existing local seams, and the architecture check continues to reject cross-DevFarm private imports. Focused/full regression and exact-head CI remain green. See [`devfarm-resource-pool-refactor-20260915.json`](../spec/v2/evidence/devfarm-resource-pool-refactor-20260915.json).
- Worker admission responsibility refactor: activation, qualification, trusted no-charge billing admission, and local-provider exclusion now live in the protected `scripts/devfarm_worker_admission.py` boundary; Worker execution keeps compatibility imports but does not own its eligibility policy. See [`devfarm-worker-admission-refactor-20260915.json`](../spec/v2/evidence/devfarm-worker-admission-refactor-20260915.json).
- Additional DevFarm responsibility refactor: read-only plan queries, assigned Provider materialization, Worker prompt composition, and bounded Worker output/metric projection are separated into explicit development-only modules. Commander/Supervisor/Host authority, Egress, Verification, UNKNOWN/reconciliation, and D9 boundaries are unchanged. See [`devfarm-responsibility-refactor-20260915.json`](../spec/v2/evidence/devfarm-responsibility-refactor-20260915.json).
- Worker boundary refactor continuation: exact Git-object input reading is now injected into a Host-owned Egress composition, and live Worker Provider identity/authority validation is centralized in the protected admission boundary. Worker execution retains compatibility aliases only. See [`devfarm-worker-boundary-refactor-20260915.json`](../spec/v2/evidence/devfarm-worker-boundary-refactor-20260915.json).
- DevFarm service-boundary refactor: shared repository/Git primitives, deterministic Host integration, and compact ReviewPacket construction now have explicit public development-only modules. Commander/Supervisor consume those services; compatibility wrappers remain only at existing public seams. Behavior, Host authority, approval, UNKNOWN/reconciliation, and D9 boundaries are unchanged. See [`devfarm-service-boundary-refactor-20260915.json`](../spec/v2/evidence/devfarm-service-boundary-refactor-20260915.json).
- Supervisor resume composition refactor: assigned Provider reconstruction now lives in `scripts/devfarm_resume.py`; MCP consumes that public Host boundary directly and Supervisor retains only a compatibility wrapper. Plan advancement, dispatch, retry, approval, integration, and UNKNOWN/reconciliation semantics are unchanged. See [`devfarm-resume-composition-refactor-20260915.json`](../spec/v2/evidence/devfarm-resume-composition-refactor-20260915.json).
- Bounded repository input refactor: Supervisor and Self-Improvement now share `scripts.devfarm_repository.read_bounded_json` for repository containment, size limits, and JSON parsing errors. No authority or external-effect semantics changed. See [`devfarm-bounded-json-refactor-20260915.json`](../spec/v2/evidence/devfarm-bounded-json-refactor-20260915.json).
- Worker/Artifact boundary refactor: latest Worker result projection loading and validation now live in `scripts.devfarm_artifacts`; Worker execution no longer owns that artifact path/parser responsibility. Result validation and all Host/authority boundaries remain unchanged. See [`devfarm-worker-artifact-refactor-20260915.json`](../spec/v2/evidence/devfarm-worker-artifact-refactor-20260915.json).
- Worker Manifest boundary refactor: manifest loading, identity binding, and plan ownership containment now live in `scripts.devfarm_manifests`; Commander, integration, Self-Repair, and Supervisor share the same Host boundary. See [`devfarm-manifest-boundary-refactor-20260915.json`](../spec/v2/evidence/devfarm-manifest-boundary-refactor-20260915.json).
- Host failure diagnostics: bounded `host_failure_category` and `host_failure_type` projections are retained in Worker metrics when the Host subprocess provides them; unrecognized categories and raw values are dropped. This improves classification without changing retry, failover, or reconciliation policy.
- Transport diagnostic taxonomy: Provider adapters and the Host subprocess now preserve bounded `transport_failure_category`, `transport_stage`, exception type, errno, and winerror projections for DNS, connect, reset, TLS, and timeout observations. These fields contain no exception text or response body and do not change retry, failover, or UNKNOWN/reconciliation semantics. See [`transport-diagnostics-taxonomy-20260917.json`](../spec/v2/evidence/transport-diagnostics-taxonomy-20260917.json).
- Network/authority operator boundary: standard Commander/Supervisor Worker dispatch, Planner, and Critic composition can route through the static Host one-shot process boundary; transport diagnostics preserve sandbox/local/provider categories, per-dispatch Egress Manifest metadata is durably retained without source content, and terminal Commander Plans can be explicitly superseded without erasing in-flight or host-verified work. A read-only Worker egress preflight reports the exact approved provider binding, revision, path digests, and ALLOW decision without contacting a Provider.
- Host-owned Planner live boundary: the Host one-shot process re-admits discovered model evidence and passes the resolver into runtime resource composition, so a configured pool does not lose its exact L2 tier at the process boundary. A bounded normal Host-process D1 run succeeded; Codex/sandbox network denial remains separately classified and does not affect model/reliability metrics.
- Configured Free Worker lanes: explicit OpenRouter and Cloudflare no-charge bindings can now compose as exact qualified L1 Worker resources even when dynamic Model Evidence is absent; stricter L2/L3 admission still requires current model evidence. The separate production-code Worker attempt through the OpenRouter free lane reached Host dispatch but closed as `reconciliation_required` before patch generation, so it is not D2 success. See [`d2-production-worker-reconciliation-20260915.json`](../spec/v2/evidence/d2-production-worker-reconciliation-20260915.json).
- Guardian operator boundary: `guardian serve` delegates only to existing bounded reconciliation at a default six-second cadence, while the Windows Task Scheduler registration command is static and dry-run by default. No OS registration, deployed crash recovery, or arbitrary command execution is claimed.
- Guardian OS diagnostic: Work Address `1-A-1`/`1-A-4` has the bounded read-only status, static profile, dry-run registration, disable, and unregister plans. The default repository-local registration now omits redundant long path arguments, reports its 261-character `/TR` budget, and classifies scheduler failures without retaining raw output. A bounded `ONSTART` apply and a separately named temporary `ONLOGON` permission probe were attempted after explicit approval; both were rejected as `access_denied`, no task was created, and OS registration remains `NOT_VERIFIED`. The absolute `scripts/devfarm_guardian.py` launcher remains working-directory independent. See [`guardian-os-registration-diagnostic-20260916.json`](../spec/v2/evidence/guardian-os-registration-diagnostic-20260916.json).
- Real local Guardian rolling/rollback: Work Address `1-B`/`1-C` now has real `SubprocessProcessRuntime` coverage. An old generation remains running until a new generation's marker health passes, then is stopped; a temporary Git known-good revision is materialized through `RevisionPinnedRuntimeStore` and promoted through the same rolling boundary. The result is local Host evidence only; OS-scheduled/deployed crash recovery remains unverified. See [`guardian-real-rolling-rollback-20260916.json`](../spec/v2/evidence/guardian-real-rolling-rollback-20260916.json).
- D9 approval persistence audit: Work Address `1-D-1`/`1-D-3` confirmed reuse of the existing SQLite/JSON StateStore approval repository, expiry/revoke/consume-once semantics, `RepairExecutionRequest` digest binding, and rejection of mismatched candidate/patch/revision reuse. The older audit is retained as historical local boundary evidence; the later bounded D9 Dogfood record separately proves one exact production-repair approval consumption and rollback. See [`d9-production-approval-audit-20260916.json`](../spec/v2/evidence/d9-production-approval-audit-20260916.json) and [`d9-dogfood-real-repair-20260916.json`](../spec/v2/evidence/d9-dogfood-real-repair-20260916.json).

- Commander plan shape, dependency, ownership, assignment, work-address, and delegation validation now live in the role-neutral `scripts.devfarm_plan_validation` boundary. Commander retains only compatibility exports; persistence, dispatch, verification, recovery, and integration remain separate. `1290 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-plan-validation-refactor-20260915.json`](../spec/v2/evidence/devfarm-plan-validation-refactor-20260915.json).
- Read-only active-plan and legacy ownership projection now lives in `scripts.devfarm_plan_ownership`; Commander retains locking, cross-plan conflict decisions, and ownership authority. `1291 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-plan-ownership-refactor-20260915.json`](../spec/v2/evidence/devfarm-plan-ownership-refactor-20260915.json).
- ReviewPacket and Worker now use the shared `scripts.devfarm_repository.read_json` boundary; duplicate artifact JSON readers were removed without changing manifest, Egress, Host Verification, UNKNOWN/reconciliation, or D9 semantics. `1292 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-artifact-json-reader-refactor-20260915.json`](../spec/v2/evidence/devfarm-artifact-json-reader-refactor-20260915.json).
- Guardian static profile loading now uses the same Host-owned repository JSON reader, including bounded decode-error normalization; Guardian profile validation, process authority, and reconciliation behavior are unchanged. `1293 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-guardian-json-reader-refactor-20260915.json`](../spec/v2/evidence/devfarm-guardian-json-reader-refactor-20260915.json).
- Codex attempt manifest loading and parallel DevFarm assignment normalization now use the shared Host-owned repository JSON reader; worker validation, attempt identity, Host Verification, and failure artifact semantics are unchanged. `1295 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-manifest-reader-refactor-20260915.json`](../spec/v2/evidence/devfarm-manifest-reader-refactor-20260915.json).
- Immutable verification-record loading now uses the shared Host-owned repository JSON reader, and plan validation no longer imports unused repository Git primitives. Invalid verification records remain skipped as before. `1296 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-verification-reader-refactor-20260915.json`](../spec/v2/evidence/devfarm-verification-reader-refactor-20260915.json).
- `DevFarmError` now lives in a neutral development-only module, so `scripts.devfarm_repository` no longer depends on the monolithic CLI module; the CLI itself uses the shared JSON reader. Existing `scripts.devfarm.DevFarmError` imports remain compatible. `1297 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-error-boundary-refactor-20260915.json`](../spec/v2/evidence/devfarm-error-boundary-refactor-20260915.json).
- DevFarm contract validation is now isolated in `scripts.devfarm_contracts`; Worker, Commander, Planner, Reviewer, Artifact, Verification, and integration consumers import neutral contract/error boundaries instead of the CLI barrel. `scripts/check_architecture.py` rejects regression to those contract imports, while `scripts.devfarm` retains compatibility exports for operators and tests. `1300 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-contract-validation-refactor-20260915.json`](../spec/v2/evidence/devfarm-contract-validation-refactor-20260915.json).
- DevFarm workspace lifecycle operations are now isolated in `scripts.devfarm_workspace`; internal consumers import `init_farm`, manifest/result writers, and worktree preparation from the explicit boundary while `scripts.devfarm` retains compatibility exports. The workspace slice preserved existing ownership, verification, Egress, integration, and UNKNOWN/reconciliation semantics with `1301 passed, 1 skipped` and exact-head CI. See [`devfarm-workspace-boundary-refactor-20260915.json`](../spec/v2/evidence/devfarm-workspace-boundary-refactor-20260915.json).
- DevFarm ReviewPacket/ReviewDecision normalization is now isolated in `scripts.devfarm_review_protocol`; plan validation, ReviewPacket construction, and Supervisor consumers use that neutral contract boundary while `scripts.devfarm_supervisor_protocol` retains compatibility exports for Supervisor metadata callers. Authority, raw-output rejection, D7 candidate, D9, and UNKNOWN/reconciliation semantics remain unchanged. `1302 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-review-contract-refactor-20260915.json`](../spec/v2/evidence/devfarm-review-contract-refactor-20260915.json).
- Supervisor status/heartbeat/wake/metrics metadata is now isolated in `scripts.devfarm_supervisor_metadata`; `scripts.devfarm_supervisor_protocol` is a compatibility facade and ReviewPacket/ReviewDecision remain in their neutral contract module. Supervisor action boundaries, D7/D9 authority, and UNKNOWN/reconciliation semantics are unchanged. `1307 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-supervisor-metadata-refactor-20260915.json`](../spec/v2/evidence/devfarm-supervisor-metadata-refactor-20260915.json).
- Supervisor CLI parsing and operator command dispatch are now isolated in `scripts.devfarm_supervisor_cli`; `scripts.devfarm_supervisor.main` remains a compatibility entrypoint. The existing Supervisor/Commander/Host authority boundaries and direct script invocation remain unchanged. `1308 passed, 1 skipped` and exact-head CI are recorded in [`devfarm-supervisor-cli-refactor-20260915.json`](../spec/v2/evidence/devfarm-supervisor-cli-refactor-20260915.json).

## Partially implemented / not verified

- Compression live availability is `NOT_VERIFIED`: the latest one-shot smoke reached the fixed endpoint through the configured Windows Credential Manager path but received HTTP 403. This is an endpoint/edge authentication boundary, not evidence that the downstream Gemini key was exercised; no automatic retry was made. The client exposes only bounded diagnostic code/header presence metadata (`http_forbidden`, `X-Request-ID`, `Server`, `CF-Ray`); no token or raw response is stored. See [`compression-service-smoke-20260916.json`](../spec/v2/evidence/compression-service-smoke-20260916.json) and the prior contract record [`compression-service-connection-20260914.json`](../spec/v2/evidence/compression-service-connection-20260914.json).
- D4 same-operation resume is `NOT_AVAILABLE` for the concrete Codex backend without a formal external discovery API. The safe result is `UNKNOWN`/reconciliation, not inferred resume or blind restart.
- Process Coordination remains Host/local foundation rather than a production daemon: peer/store/mailbox/immutable artifacts, work-position checkpoints, generation fencing, static Guardian process execution, bounded six-second reconciliation serve, drain, pinned release, real local process rolling, and real local known-good rollback are verified. The approved Task Scheduler apply was rejected by host permission (`access_denied`), so OS Service/Task Scheduler installation and deployed Guardian recovery remain unverified. The bounded D9 dogfood repair and local runtime promotion/rollback are now verified separately.
- D5 remains a transport-neutral Supervisor adapter for planning operations. A bounded injectable JSON-lines client now exists only for the separate Human Proxy and Expert Assist roles; no external Codex MCP endpoint is configured, and Planner mutation authority remains unimplemented.
- D3 Worker reliability remains conditional. A bounded recurrence of malformed Python patches was classified as `patch_format_failure` / `host_verification_failure` / `model_output_invalid`; the Worker prompt now states syntax-completeness, delimiter-balance, and JSON-safe replacement contracts, while the validator remains fail-closed. Host-side bounded full-file replacement materialization now accepts text or line-array forms, performs exact-revision/content/scope/secret checks, and generates the diff on the Host; focused and full regression pass, but live Stage 5 remains unverified. See [`d3-worker-reliability-observation-20260914.json`](../spec/v2/evidence/d3-worker-reliability-observation-20260914.json) and [`phase8-multirole-live-attempts-20260916.json`](../spec/v2/evidence/phase8-multirole-live-attempts-20260916.json).
- Stage 5 fresh two-Implementer observation: current-base r6 dispatched two non-overlapping production tasks with Worker ownership and zero Codex direct implementation, but neither reached Host Verification. One was correctly stopped by the Egress secret scanner because an existing test file contained secret-shaped fixture literals; the sibling was stopped by the local network policy before Provider request. The plan was superseded without replay. A distinct secret-safe r7 plan was later authorized but its external execution was rejected before any Provider request. The subsequent free-3 runs are recorded separately as production Worker subgate evidence; they do not retroactively close the r6/r7 live multi-role gate. See [`phase8-multirole-live-attempt-r6-20260916.json`](../spec/v2/evidence/phase8-multirole-live-attempt-r6-20260916.json), [`phase8-multirole-egress-preflight-r7-20260916.json`](../spec/v2/evidence/phase8-multirole-egress-preflight-r7-20260916.json), and [`phase8-live-production-worker-integration-20260916.json`](../spec/v2/evidence/phase8-live-production-worker-integration-20260916.json).
- Free L2 Reviewer shadow has two live proposal-only comparison samples and remains non-authoritative. The bounded D7 candidate cycle is live-evidence verified, but official-branch Codex-less integration is not enabled. D8 Host F0–F2 composition and the D9 deterministic candidate/approval-bound Host adapter are verified; a real D9 Worker-generated candidate was approved, integrated, promoted through a pinned local runtime, health-checked, and rolled back with zero Codex direct implementation. Model-driven diagnosis and automatic unrestricted repair remain unconnected. Evidence: [`d9-dogfood-real-repair-20260916.json`](../spec/v2/evidence/d9-dogfood-real-repair-20260916.json).

## External and frozen

- G6O1 is `DEFERRED_FROZEN`, `NOT VERIFIED`, and `roadmap_blocking=false`. Original paid-provider, worst-case billing, and deployment-owned budget requirements remain in [`spec/v2/G6O1_DEFERRED.md`](../spec/v2/G6O1_DEFERRED.md) and [`spec/v2/GATE_STATUS.json`](../spec/v2/GATE_STATUS.json).
- OpenAI API, Claude API, real paid-provider qualification, OS-level sandbox evidence, Production auto-deploy, Discord live Gateway/Portal operation, and Virtual Office UI remain outside formal Gate promotion. The thin Discord local adapter, standard Core composition, and local outbound projection are non-Gate evidence; live Discord message/button E2E remains pending an interactive client and direct live observation. Compression is no longer frozen, but it is only a fixed payload optimization and never G6O1 billing/evidence.
- Static Host Verification remains contained host execution, not an OS filesystem/network sandbox.

## Current blockers and boundaries

- External Compression authentication and external Codex MCP endpoint E2E are unverified/unconnected; neither is silently treated as complete. The local JSON-lines adapter is only a bounded injectable transport for Human/Expert role separation.
- Historical production Worker failures remain closed without blind replay: the documentation attempt saw `WinError 10013`, OpenRouter closed at `reconciliation_required`, Cloudflare r3 failed Host patch validation, r4 was `local_network_policy_denied`, and r5 returned invalid JSON. The later free-3 lane succeeded through the same Host-owned boundary; these failures remain classified evidence and are not counted as Worker capability failures.
- Planner Shadow now separates Provider-preflight admission/resource-pool failures from post-invocation transport and external UNKNOWN outcomes. Pre-provider blocks are `blocked_local` with `reconciliation_required=false`; post-boundary transport failures retain the existing bounded taxonomy and no-blind-replay rule.
- The free-3 no-charge qualification was promoted after Human approval into the protected capability matrix, and its production Worker integration is recorded in [`d2-production-worker-integration-20260916.json`](../spec/v2/evidence/d2-production-worker-integration-20260916.json). The qualification remains text-only with unknown quota telemetry; no tool-call or quota guarantee is inferred.
- External API/session settle polling has no applicable D4 implementation currently. If a future external readiness/discovery poll is added, use approximately 6 seconds with finite attempts and a deadline. Do not change request/provider timeouts or UNKNOWN-effect resend semantics.
- Model discovery and benchmark evidence are observation inputs, not routing grants. Exact current qualification, capability, billing, privacy, quota, health, and binding admission remain required.
- 2026-09-22 R9 refresh: read-only discovery refreshed four Gemini bindings (232 current catalog entries) and the benchmark snapshot. Current diagnostic reports 32 static-eligible rows, 5 runtime-unknown rows, and final eligible 0 because the diagnostic does not own runtime admission; this is not an empty candidate pool. Four exact no-charge, qualified L2 identities entered a fresh bounded Host-process pool; three distinct quota domains returned confirmed `provider_unavailable`, yielding `pool_exhausted`. The independent Critic was configured but not invoked, and no Planner proposal/Commander Plan/Worker/Reviewer/integration was created. No prior UNKNOWN replay or L1 downgrade occurred. See [`model-evidence-refresh-r9-planner-blocker-20260922.json`](../spec/v2/evidence/model-evidence-refresh-r9-planner-blocker-20260922.json).
- 2026-09-22 Ollama local runtime: exact `qwen3.5:9b` was installed through the explicitly authorized pull and verified through the loopback HTTP lifecycle manager. Cold load, cold/warm inference, `keep_alive=10m`, and unload were observed; the model was not promoted beyond the explicit `L1_LOCAL_TRIAL` tier. The fresh local Worker roots exercised bounded output failures, patch/application failures, Host Verification, proposal-only Reviewer Shadow, and final Codex/Host REWORK, but no local patch reached deterministic integration within the finite attempt budget. This is `OLLAMA_LOCAL_E2E=PARTIAL_BLOCKED`, not Phase 8 activation evidence. The Host child timeout propagation fix is recorded in the current implementation slice. See [`ollama-local-lifecycle-e2e-20260922.json`](../spec/v2/evidence/ollama-local-lifecycle-e2e-20260922.json).
- 2026-09-22 Ollama Planner convergence: a fresh `qwen3.5:9b` L1 local Planner response-contract failure was corrected once by a distinct `qwen3:8b` L1 proposal-only Critic, and the corrected proposal passed the existing Host planning validator with two bounded child entries. A separate fresh request reached the same-signature limit and stopped as `NON_CONVERGING`; neither observation mutated Tasks/Git or replayed an UNKNOWN effect. This verifies the explicit local Critic binding and bounded Planner convergence only; it does not close the Worker/integration chain or Phase 8 LIVE_ACTIVATION. See [`ollama-local-planner-convergence-20260922.json`](../spec/v2/evidence/ollama-local-planner-convergence-20260922.json).
- 2026-09-22 Ollama Worker output contract: the local Ollama adapter now forwards Host-owned JSON schema through `/api/chat`, and local Worker requests use a bounded file-replacement contract while remote Worker requests remain schema-free. A fresh local root then recorded qwen3.5 output-contract failures, one bounded same-tier reassignment to qwen3:8b, a qwen3 transport HTTP 400, and a sibling egress rejection; all attempts stopped before Host Verification/integration and were superseded without replay. This is `OLLAMA_LOCAL_E2E=PARTIAL_BLOCKED` and AR1 partial evidence, not Phase 8 activation. See [`ollama-local-worker-convergence-20260922.json`](../spec/v2/evidence/ollama-local-worker-convergence-20260922.json).
- 2026-09-22 Ollama Worker line-array convergence: after a bounded prompt refinement, a fresh qwen3.5:9b root still produced one embedded-newline line-array violation and one `file_replacements` path-scope violation. Host deterministic validation rejected both; no Host Verification, Reviewer, integration, or dependent continuation occurred, and the plan was superseded without replay. This remains `OLLAMA_LOCAL_E2E=PARTIAL_BLOCKED`; the model is not promoted beyond `L1_LOCAL_TRIAL`, and Phase 8 is unchanged. See [`ollama-local-worker-linearray-convergence-20260922.json`](../spec/v2/evidence/ollama-local-worker-linearray-convergence-20260922.json).
- 2026-09-22 Ollama Worker micro-root closeout: a final one-attempt root using two very small, non-overlapping production modules still failed deterministic output validation (`known_issues` scalar and disallowed `notes` path). The root was superseded without replay; no Host Verification, Reviewer, integration, or dependent continuation occurred. `OLLAMA_LOCAL_E2E` remains `PARTIAL_BLOCKED`, qwen3.5 remains `L1_LOCAL_TRIAL`, and Phase 8 is unchanged. See [`ollama-local-worker-micro-root-20260922.json`](../spec/v2/evidence/ollama-local-worker-micro-root-20260922.json).
- 2026-09-23 Ollama local model pool: `qwen3.5:4b`, `qwen3.5:9b`, and the canonical registry tag `gemma4:12b` are installed and exposed as exact local bindings. `qwen3.5:9b` is the primary route, `gemma4:12b` is the only automatic fallback, and `qwen3.5:4b` remains installed/history-only and inactive for automatic routing. Sequential loopback load, plain inference, structured JSON inference, and unload passed for the locally exercised models. Pre-chat lifecycle failure is failover-safe; post-chat transport remains reconciliation-required. All local models remain `L1_LOCAL_TRIAL`, and Phase 8/D9 Production Deployment Gates are unchanged. Evidence: [`ollama-local-model-pool-20260923.json`](../spec/v2/evidence/ollama-local-model-pool-20260923.json).
- The active `v2/bootstrap` GitHub ruleset requires `kernel (3.10)`, `kernel (3.11)`, and `provider-smoke`, and prevents deletion/non-fast-forward updates. The current authenticated direct-push identity is a configured bypass actor, so remote push acceptance does not replace exact-head CI evidence. No local artifact promotes a Gate.

## Immediate next target

0. Keep the Discord and local runtime evidence in their verified scope. PR #148 makes no-charge proposal-only Worker choices visible but does not provide a formal L2/runtime route. Continue the active work selected by devflow Control #15; do not block unrelated safe/local work on a remote Provider, and never replay an UNKNOWN operation.
1. Preserve the completed non-Gate Gemini bootstrap root in [`phase8-bootstrap-admitted-nongate-20260927.json`](../spec/v2/evidence/phase8-bootstrap-admitted-nongate-20260927.json). It proves the existing multi-role chain can complete on a trusted bootstrap-admitted route, but does not change `RUNTIME_ELIGIBLE=0` or the formal Gate.
2. Use qwen3.5:9b as the primary local route and gemma4:12b as the only automatic fallback. Keep qwen3.5:4b installed but inactive for automatic routing. Preserve the existing local results as non-Gate evidence and do not repeat them without a changed hypothesis or newly admitted route.
3. Start a formal R9 fresh root only after a newly observed exact route passes current capability, qualification, billing, privacy, quota, health, and runtime admission, using a fresh request identity. Proposal-only no-charge candidates may support bounded non-Gate Worker work with Host Verification; they do not satisfy or bypass formal R9 admission. Never replay UNKNOWN effects.
4. `AR1` live recovery remains open and is only consumed by a natural FORMAT/PATCH or SEMANTIC/TEST failure: classify, select one bounded action, create a fresh Worker attempt, verify, review, and integrate. A first-pass success must remain a success and must not be manufactured into AR1.
5. Keep `D9_PRODUCTION_DEPLOYMENT` deferred; do not retry the rejected OS registration without a changed Host permission context.
6. After Phase 8 live activation, proceed to R10 weak-model convergence benchmark; then Stage 6 benchmark, formal Operation/MCP, and UI-entry readiness. Keep all Gate promotions evidence-based.

The ordered roadmap is [`docs/V2_DETAILED_ROADMAP.md`](V2_DETAILED_ROADMAP.md),
and the compact operational procedure is [`docs/CODEX_DAILY_DOGFOOD.md`](CODEX_DAILY_DOGFOOD.md).

## Evidence index

- D4 Codex session discovery boundary: [`codex-session-restart-discovery-20260914.json`](../spec/v2/evidence/codex-session-restart-discovery-20260914.json)
- Discord conversation runtime waits, intent, archival, and bounded local search: [`discord-conversation-runtime-20260924.json`](../spec/v2/evidence/discord-conversation-runtime-20260924.json)
- Read-only current model catalog candidate: [`model-catalog-r9-refresh-20260924.json`](../spec/v2/evidence/model-catalog-r9-refresh-20260924.json)
- External Provider access diagnostic: [`external-provider-access-diagnostic-20260924.json`](../spec/v2/evidence/external-provider-access-diagnostic-20260924.json)
- Discord Human UI MVP finalization: [`discord-mvp-finalization-20260924.json`](../spec/v2/evidence/discord-mvp-finalization-20260924.json)
- Discord conversation-runtime next local slice (active WAIT checkpoint, rich context/reply chain, durable history cursor, archive throttle, CHAT/FOLLOW_UP, and post-send logging): [`discord-conversation-runtime-next-20260924.json`](../spec/v2/evidence/discord-conversation-runtime-next-20260924.json)
- D5 MCP runtime adapter boundary: [`mcp-runtime-adapter-20260914.json`](../spec/v2/evidence/mcp-runtime-adapter-20260914.json)
- Compression client/live smoke boundary: [`compression-service-connection-20260914.json`](../spec/v2/evidence/compression-service-connection-20260914.json)
- Latest bounded Compression smoke: [`compression-service-smoke-20260916.json`](../spec/v2/evidence/compression-service-smoke-20260916.json)
- Planner Critic bounded observation projection: [`planner-critic-observation-projection-20260917.json`](../spec/v2/evidence/planner-critic-observation-projection-20260917.json)
- Planner Critic bounded failure observation projection: [`planner-critic-failure-observation-20260917.json`](../spec/v2/evidence/planner-critic-failure-observation-20260917.json)
- Ollama local lifecycle and bounded E2E observation: [`ollama-local-lifecycle-e2e-20260922.json`](../spec/v2/evidence/ollama-local-lifecycle-e2e-20260922.json)
- Discord standard-runner/Core composition and rejected-ingress boundary: [`discord-core-runner-composition-20260923.json`](../spec/v2/evidence/discord-core-runner-composition-20260923.json)
- Discord Core interrupt consumer and Approval boundary: [`discord-core-interrupt-approval-20260923.json`](../spec/v2/evidence/discord-core-interrupt-approval-20260923.json)
- Ollama local Planner bounded convergence: [`ollama-local-planner-convergence-20260922.json`](../spec/v2/evidence/ollama-local-planner-convergence-20260922.json)
- Ollama local Worker bounded convergence: [`ollama-local-worker-convergence-20260922.json`](../spec/v2/evidence/ollama-local-worker-convergence-20260922.json)
- Ollama local Worker line-array convergence: [`ollama-local-worker-linearray-convergence-20260922.json`](../spec/v2/evidence/ollama-local-worker-linearray-convergence-20260922.json)
- Ollama local Worker micro-root closeout: [`ollama-local-worker-micro-root-20260922.json`](../spec/v2/evidence/ollama-local-worker-micro-root-20260922.json)
- Phase 8 Worker contract, production-shape preflight, and bounded local fallback handoff: [`phase8-worker-contract-fallback-20260926.json`](../spec/v2/evidence/phase8-worker-contract-fallback-20260926.json)
- Phase 8 fresh local L1 root through integration and dependent continuation: [`phase8-local-e2e-20260926.json`](../spec/v2/evidence/phase8-local-e2e-20260926.json)
- Phase 8 fresh local root with distinct proposal-only Gemma4 Reviewer and bounded terminal projection: [`phase8-local-independent-reviewer-20260926.json`](../spec/v2/evidence/phase8-local-independent-reviewer-20260926.json)
- Phase 8 trusted no-charge bootstrap-admitted remote multi-role completion (non-Gate): [`phase8-bootstrap-admitted-nongate-20260927.json`](../spec/v2/evidence/phase8-bootstrap-admitted-nongate-20260927.json)
- Phase 8 Host Gemini core binding composition and Planner-shaped liveness attempt: [`phase8-host-core-binding-planner-20260928.json`](../spec/v2/evidence/phase8-host-core-binding-planner-20260928.json)
- Gemini free-4/3.8 availability blocker: [`gemini-free-4-3.8-qualification-20260928.json`](../spec/v2/evidence/gemini-free-4-3.8-qualification-20260928.json)
- Gemini free-5/3.8 bounded text/tool liveness: [`gemini-free-5-3.8-qualification-20260928.json`](../spec/v2/evidence/gemini-free-5-3.8-qualification-20260928.json)
- Read-only current Provider model catalog candidate refresh: [`model-catalog-r9-refresh-20260927.json`](../spec/v2/evidence/model-catalog-r9-refresh-20260927.json)
- Transport-stage provenance and WinError diagnostic hardening: [`transport-stage-provenance-20260927.json`](../spec/v2/evidence/transport-stage-provenance-20260927.json)
- Ollama local Worker rebind follow-up: [`ollama-local-worker-rebind-followup-20260923.json`](../spec/v2/evidence/ollama-local-worker-rebind-followup-20260923.json)
- Operational Human Proxy / Expert Assist / local self-update: [`operational-human-assist-self-update-local-20260923.json`](../spec/v2/evidence/operational-human-assist-self-update-local-20260923.json)
- Latest read-only R9 candidate diagnostic: [`model-candidate-diagnostic-20260923.json`](../spec/v2/evidence/model-candidate-diagnostic-20260923.json)
- Ollama local Host-timeout/convergence follow-up: [`ollama-local-timeout-convergence-20260923.json`](../spec/v2/evidence/ollama-local-timeout-convergence-20260923.json)
- Ollama local qwen4/gemma4 model-pool and lifecycle evidence: [`ollama-local-model-pool-20260923.json`](../spec/v2/evidence/ollama-local-model-pool-20260923.json)
- Bounded convergence R7/R8 runtime evidence: [`bounded-convergence-runtime-r7-r8-20260917.json`](../spec/v2/evidence/bounded-convergence-runtime-r7-r8-20260917.json)
- R9 model evidence refresh and fresh Planner availability blocker: [`model-evidence-refresh-r9-planner-blocker-20260922.json`](../spec/v2/evidence/model-evidence-refresh-r9-planner-blocker-20260922.json)
- R9 fresh L2 Planner availability blocker: [`phase8-planner-fresh-provider-unavailable-20260917.json`](../spec/v2/evidence/phase8-planner-fresh-provider-unavailable-20260917.json)
- Planner Shadow local admission diagnostics: [`planner-shadow-local-admission-diagnostics-20260917.json`](../spec/v2/evidence/planner-shadow-local-admission-diagnostics-20260917.json)
- Planner Shadow bounded convergence wiring: [`planner-shadow-bounded-convergence-20260917.json`](../spec/v2/evidence/planner-shadow-bounded-convergence-20260917.json)
- Phase 8 alternate Planner availability observation: [`phase8-planner-alternate-provider-unavailable-20260917.json`](../spec/v2/evidence/phase8-planner-alternate-provider-unavailable-20260917.json)
- Compression Credential Manager smoke and 403 boundary: [`compression-service-smoke-20260916.json`](../spec/v2/evidence/compression-service-smoke-20260916.json)
- D8 bounded Host F0–F2 composition: [`d8-self-improvement-composition-20260914.json`](../spec/v2/evidence/d8-self-improvement-composition-20260914.json)
- D9 bounded repair candidate policy: [`d9-repair-candidate-policy-20260914.json`](../spec/v2/evidence/d9-repair-candidate-policy-20260914.json)
- D9 approval-bound execution preflight: [`d9-repair-approval-preflight-20260914.json`](../spec/v2/evidence/d9-repair-approval-preflight-20260914.json)
- D9 temporary-Git Host integration composition: [`d9-repair-host-integration-20260914.json`](../spec/v2/evidence/d9-repair-host-integration-20260914.json)
- D9 live Worker candidate materialization: [`d9-repair-live-worker-candidate-20260914.json`](../spec/v2/evidence/d9-repair-live-worker-candidate-20260914.json)
- D9 latest real-mutation readiness review: [`d9-real-mutation-readiness-review-20260916-02.json`](../spec/v2/evidence/d9-real-mutation-readiness-review-20260916-02.json)
- D9 Dogfood/Production gate separation: [`d9-gate-separation-20260916.json`](../spec/v2/evidence/d9-gate-separation-20260916.json)
- D9 Dogfood trial readiness review: [`d9-dogfood-trial-readiness-20260916.json`](../spec/v2/evidence/d9-dogfood-trial-readiness-20260916.json)
- Guardian OS registration diagnostic: [`guardian-os-registration-diagnostic-20260916.json`](../spec/v2/evidence/guardian-os-registration-diagnostic-20260916.json)
- Guardian real local rolling/rollback: [`guardian-real-rolling-rollback-20260916.json`](../spec/v2/evidence/guardian-real-rolling-rollback-20260916.json)
- D9 production approval persistence audit: [`d9-production-approval-audit-20260916.json`](../spec/v2/evidence/d9-production-approval-audit-20260916.json)
- Host Windows path boundary hardening: [`host-windows-path-boundary-20260916.json`](../spec/v2/evidence/host-windows-path-boundary-20260916.json)
- Phase 8 Stage 5 fresh live observation: [`phase8-multirole-live-attempt-r6-20260916.json`](../spec/v2/evidence/phase8-multirole-live-attempt-r6-20260916.json)
- Phase 8 Stage 5 r7 Egress preflight: [`phase8-multirole-egress-preflight-r7-20260916.json`](../spec/v2/evidence/phase8-multirole-egress-preflight-r7-20260916.json)
- Network, authority, egress, supersession, and Guardian operator boundary: [`network-authority-guardian-20260915.json`](../spec/v2/evidence/network-authority-guardian-20260915.json)
- Bounded transport diagnostic taxonomy: [`transport-diagnostics-taxonomy-20260917.json`](../spec/v2/evidence/transport-diagnostics-taxonomy-20260917.json)
- Planner response-contract correlation: [`planner-response-correlation-20260917.json`](../spec/v2/evidence/planner-response-correlation-20260917.json)
- Planner Shadow bounded error projection: [`planner-shadow-bounded-error-projection-20260917.json`](../spec/v2/evidence/planner-shadow-bounded-error-projection-20260917.json)
- Planner transport request correlation: [`planner-transport-request-correlation-20260917.json`](../spec/v2/evidence/planner-transport-request-correlation-20260917.json)
- Planner Shadow unexpected-failure redaction: [`planner-shadow-unexpected-failure-redaction-20260917.json`](../spec/v2/evidence/planner-shadow-unexpected-failure-redaction-20260917.json)
- Planner response-contract structured classification: [`planner-response-contract-structured-classification-20260917.json`](../spec/v2/evidence/planner-response-contract-structured-classification-20260917.json)
- Independent Planner Critic contract and separate L1 pool composition: [`planner-independent-critic-contract-20260917.json`](../spec/v2/evidence/planner-independent-critic-contract-20260917.json)
- Planner Critic failure request correlation: [`planner-critic-failure-correlation-20260917.json`](../spec/v2/evidence/planner-critic-failure-correlation-20260917.json)
- Planner Critic lazy public boundary: [`planner-critic-public-boundary-20260917.json`](../spec/v2/evidence/planner-critic-public-boundary-20260917.json)
- Planner Critic CLI failure projection: [`planner-critic-cli-failure-projection-20260917.json`](../spec/v2/evidence/planner-critic-cli-failure-projection-20260917.json)
- Planner/Critic fresh live route observation: [`planner-critic-live-probe-20260917.json`](../spec/v2/evidence/planner-critic-live-probe-20260917.json)
- Static/runtime model candidate projection: [`model-candidate-runtime-projection-20260917.json`](../spec/v2/evidence/model-candidate-runtime-projection-20260917.json)
- Local Operation runtime coordinator: [`operation-runtime-coordinator-local-20260917.json`](../spec/v2/evidence/operation-runtime-coordinator-local-20260917.json)
- Local Coordinator live idle-to-work/restart: [`operation-runtime-live-idle-restart-20260917.json`](../spec/v2/evidence/operation-runtime-live-idle-restart-20260917.json)
- Bounded alternate Gemini qualification observation: [`gemini-worker-free-2-qualification-20260915.json`](../spec/v2/evidence/gemini-worker-free-2-qualification-20260915.json)
- Bounded Gemini free-3 qualification observation: [`gemini-worker-free-3-qualification-20260915.json`](../spec/v2/evidence/gemini-worker-free-3-qualification-20260915.json)
- Coordination work/egress/Guardian foundation: [`coordination-work-egress-foundation-20260914.json`](../spec/v2/evidence/coordination-work-egress-foundation-20260914.json)
- Guardian G1–G5 local execution/fault drill: [`guardian-fault-drill-20260915.json`](../spec/v2/evidence/guardian-fault-drill-20260915.json)
- Guardian G1 real local subprocess: [`guardian-real-local-process-20260915.json`](../spec/v2/evidence/guardian-real-local-process-20260915.json)
- Guardian Windows Job Object ownership: [`guardian-job-object-20260915.json`](../spec/v2/evidence/guardian-job-object-20260915.json)
- Model catalog refresh and admission boundary: [`model-catalog-refresh-20260915.json`](../spec/v2/evidence/model-catalog-refresh-20260915.json)
- Planner configured-pool observation: [`planner-configured-pool-observation-20260915.json`](../spec/v2/evidence/planner-configured-pool-observation-20260915.json)
- Planner Host-dispatch D1 success and sandbox transport separation: [`planner-host-dispatch-d1-20260915.json`](../spec/v2/evidence/planner-host-dispatch-d1-20260915.json)
- Planner Host dispatch network-policy denial: [`planner-host-network-denial-20260916.json`](../spec/v2/evidence/planner-host-network-denial-20260916.json)
- Planner pinned Provider unavailable: [`planner-pinned-provider-unavailable-20260916.json`](../spec/v2/evidence/planner-pinned-provider-unavailable-20260916.json)
- Phase 8 live Planner invalid JSON: [`phase8-live-planner-invalid-json-20260916.json`](../spec/v2/evidence/phase8-live-planner-invalid-json-20260916.json)
- Phase 8 live Planner alternate unavailable: [`phase8-live-planner-alternate-unavailable-20260916.json`](../spec/v2/evidence/phase8-live-planner-alternate-unavailable-20260916.json)
- Planner explicit core admission/no-route: [`planner-core-no-route-20260916.json`](../spec/v2/evidence/planner-core-no-route-20260916.json)
- Phase 8 Planner conservative admission/no-route: [`phase8-planner-conservative-admission-20260916.json`](../spec/v2/evidence/phase8-planner-conservative-admission-20260916.json)
- Worker delegation transport observation: [`worker-delegation-observation-20260915.json`](../spec/v2/evidence/worker-delegation-observation-20260915.json)
- Production-code Worker reconciliation observation: [`d2-production-worker-reconciliation-20260915.json`](../spec/v2/evidence/d2-production-worker-reconciliation-20260915.json)
- Production-code Cloudflare Worker reconciliation observation: [`d2-production-worker-reconciliation-20260915-cloudflare.json`](../spec/v2/evidence/d2-production-worker-reconciliation-20260915-cloudflare.json)
- Production-code Worker output-contract blocker: [`d2-production-worker-output-contract-blocker-20260915.json`](../spec/v2/evidence/d2-production-worker-output-contract-blocker-20260915.json)
- Production-code Worker integration: [`d2-production-worker-integration-20260916.json`](../spec/v2/evidence/d2-production-worker-integration-20260916.json)
- Phase 8 live production Worker subgate: [`phase8-live-production-worker-integration-20260916.json`](../spec/v2/evidence/phase8-live-production-worker-integration-20260916.json)
- D9 real-mutation readiness review (latest): [`d9-real-mutation-readiness-review-20260916-02.json`](../spec/v2/evidence/d9-real-mutation-readiness-review-20260916-02.json)
- D9 real-mutation readiness review (historical): [`d9-real-mutation-readiness-review-20260916.json`](../spec/v2/evidence/d9-real-mutation-readiness-review-20260916.json), [`d9-real-mutation-readiness-review-20260915.json`](../spec/v2/evidence/d9-real-mutation-readiness-review-20260915.json)
- DevFarm contract-validation boundary refactor: [`devfarm-contract-validation-refactor-20260915.json`](../spec/v2/evidence/devfarm-contract-validation-refactor-20260915.json)
- DevFarm workspace-boundary refactor: [`devfarm-workspace-boundary-refactor-20260915.json`](../spec/v2/evidence/devfarm-workspace-boundary-refactor-20260915.json)
- DevFarm ReviewPacket/ReviewDecision contract refactor: [`devfarm-review-contract-refactor-20260915.json`](../spec/v2/evidence/devfarm-review-contract-refactor-20260915.json)
- D7 bounded production task admission: [`d7-bounded-production-task-admission-20260915.json`](../spec/v2/evidence/d7-bounded-production-task-admission-20260915.json)
- DevFarm Supervisor metadata contract refactor: [`devfarm-supervisor-metadata-refactor-20260915.json`](../spec/v2/evidence/devfarm-supervisor-metadata-refactor-20260915.json)
- DevFarm Supervisor CLI boundary refactor: [`devfarm-supervisor-cli-refactor-20260915.json`](../spec/v2/evidence/devfarm-supervisor-cli-refactor-20260915.json)
- Process Coordination live-peer authority boundary: [`coordination-live-peer-boundary-refactor-20260915.json`](../spec/v2/evidence/coordination-live-peer-boundary-refactor-20260915.json)
- DevFarm durable plan-state boundary refactor: [`devfarm-plan-state-refactor-20260915.json`](../spec/v2/evidence/devfarm-plan-state-refactor-20260915.json)
- DevFarm shared host-composition refactor: [`devfarm-host-composition-refactor-20260915.json`](../spec/v2/evidence/devfarm-host-composition-refactor-20260915.json)
- DevFarm Git/refinement boundary refactor: [`devfarm-git-refinement-refactor-20260915.json`](../spec/v2/evidence/devfarm-git-refinement-refactor-20260915.json)
- Adaptive refinement / Guardian hardening: [`adaptive-refinement-guardian-hardening-20260915.json`](../spec/v2/evidence/adaptive-refinement-guardian-hardening-20260915.json)
- DevFarm shared pool/refactor checkpoint: [`devfarm-resource-pool-refactor-20260915.json`](../spec/v2/evidence/devfarm-resource-pool-refactor-20260915.json)
- DevFarm Worker admission refactor checkpoint: [`devfarm-worker-admission-refactor-20260915.json`](../spec/v2/evidence/devfarm-worker-admission-refactor-20260915.json)
- DevFarm responsibility refactor checkpoint: [`devfarm-responsibility-refactor-20260915.json`](../spec/v2/evidence/devfarm-responsibility-refactor-20260915.json)
- DevFarm Worker boundary refactor checkpoint: [`devfarm-worker-boundary-refactor-20260915.json`](../spec/v2/evidence/devfarm-worker-boundary-refactor-20260915.json)
- DevFarm service-boundary refactor checkpoint: [`devfarm-service-boundary-refactor-20260915.json`](../spec/v2/evidence/devfarm-service-boundary-refactor-20260915.json)
- Supervisor resume composition refactor checkpoint: [`devfarm-resume-composition-refactor-20260915.json`](../spec/v2/evidence/devfarm-resume-composition-refactor-20260915.json)
- DevFarm bounded JSON refactor checkpoint: [`devfarm-bounded-json-refactor-20260915.json`](../spec/v2/evidence/devfarm-bounded-json-refactor-20260915.json)
- DevFarm Worker/Artifact refactor checkpoint: [`devfarm-worker-artifact-refactor-20260915.json`](../spec/v2/evidence/devfarm-worker-artifact-refactor-20260915.json)
- DevFarm Manifest boundary refactor checkpoint: [`devfarm-manifest-boundary-refactor-20260915.json`](../spec/v2/evidence/devfarm-manifest-boundary-refactor-20260915.json)
- DevFarm plan validation boundary refactor checkpoint: [`devfarm-plan-validation-refactor-20260915.json`](../spec/v2/evidence/devfarm-plan-validation-refactor-20260915.json)
- DevFarm plan ownership projection refactor checkpoint: [`devfarm-plan-ownership-refactor-20260915.json`](../spec/v2/evidence/devfarm-plan-ownership-refactor-20260915.json)
- DevFarm shared artifact JSON reader refactor checkpoint: [`devfarm-artifact-json-reader-refactor-20260915.json`](../spec/v2/evidence/devfarm-artifact-json-reader-refactor-20260915.json)
- DevFarm Guardian JSON reader refactor checkpoint: [`devfarm-guardian-json-reader-refactor-20260915.json`](../spec/v2/evidence/devfarm-guardian-json-reader-refactor-20260915.json)
- DevFarm shared manifest reader refactor checkpoint: [`devfarm-manifest-reader-refactor-20260915.json`](../spec/v2/evidence/devfarm-manifest-reader-refactor-20260915.json)
- DevFarm verification-record reader refactor checkpoint: [`devfarm-verification-reader-refactor-20260915.json`](../spec/v2/evidence/devfarm-verification-reader-refactor-20260915.json)
- DevFarm neutral error/shared CLI reader refactor checkpoint: [`devfarm-error-boundary-refactor-20260915.json`](../spec/v2/evidence/devfarm-error-boundary-refactor-20260915.json)
- Planner live D1 / D2 development evidence: [`planner-l2-live-d1-20260914.json`](../spec/v2/evidence/planner-l2-live-d1-20260914.json), [`planner-to-worker-e2e-20260914.json`](../spec/v2/evidence/planner-to-worker-e2e-20260914.json)
- Supplemental D2, D3, D6, and D7 observations: [`d2-dogfood-doc-note-20260914.json`](../spec/v2/evidence/d2-dogfood-doc-note-20260914.json), [`d3-worker-reliability-observation-20260914.json`](../spec/v2/evidence/d3-worker-reliability-observation-20260914.json), [`reviewer-shadow-20260914.json`](../spec/v2/evidence/reviewer-shadow-20260914.json), [`reviewer-shadow-20260914-02.json`](../spec/v2/evidence/reviewer-shadow-20260914-02.json), [`d7-codexless-candidate-20260914.json`](../spec/v2/evidence/d7-codexless-candidate-20260914.json)
- Model catalog and pool observations: [`spec/v2/evidence/`](../spec/v2/evidence/)
- Requirement traceability: [`spec/v2/TRACEABILITY.md`](../spec/v2/TRACEABILITY.md)
