# UPE v6.0.0 — Web Work Native-Subagent Assurance Adapter

**Adapter ID:** `web_work_native_subagent`

**Profile date:** 2026-08-14

**Status:** capability-dependent candidate adapter

**Applies to:** Web/Work hosts exposing fresh child creation and result return

This adapter no longer defines the default workflow for every material framework change. It is active only when the resolved assurance mode is `INDEPENDENT_ONCE` or `FULL_LOOP`.

## 1. Startup mode gate

Resolve before authoring begins:

```yaml
assurance_selection:
  requested_mode: AUTO | DIRECT | STANDARD | INDEPENDENT_ONCE | FULL_LOOP
  effective_mode:
  explicit_user_selection: true | false
  requested_effect:
  formal_release_requested: true | false
```

`AUTO` maps:

- simple answer/review/diagnosis → `DIRECT`;
- create/revise/implement → `STANDARD`;
- formal release → `INDEPENDENT_ONCE`;
- never → `FULL_LOOP`.

`FULL_LOOP` requires explicit user selection. “Important”, “maximum quality”, “framework”, “formal”, or model/plan labels are insufficient.

An explicit mode remains stable until the user changes it. Do not escalate from `STANDARD` because a critic imagines more polish.

## 2. Capability activation gate

The native adapter requires:

```yaml
native_review_capability:
  spawn_fresh_child: available | unavailable | unknown
  receive_child_result: available | unavailable | unknown
  fresh_without_parent_history: available | unavailable | unknown
  candidate_transport: inline_frozen_copy | immutable_reference | shared_writable_path | unknown
  send_follow_up: available | unavailable | unknown
  interrupt: available | unavailable | unknown
```

Selection requires fresh child, result return, fresh context, and frozen/immutable candidate transport. Shared writable paths are advisory only. Documentation, subscription, or the word “subagent” does not prove the operations.

Missing capability:

- does not block `DIRECT` or `STANDARD` work;
- leaves independent assurance/release `UNKNOWN` when that mode was requested;
- may produce a bounded fresh-review handoff;
- never erases the completed candidate.

## 3. `DIRECT` and `STANDARD`

This adapter is inactive.

```text
resolve
→ execute requested effect
→ deterministic/proportionate validation
→ targeted repair
→ stop at done
```

No hidden v1, Reviewer 1, Reviewer 2, review payload hash, or convergence loop is required.

## 4. `INDEPENDENT_ONCE`

Use for formal release under `AUTO` or when explicitly selected.

1. Complete and freeze the candidate and release criteria.
2. Record candidate identity/hash, evidence, deterministic results, limits, and independence facts.
3. Spawn one fresh read-only reviewer with no candidate authorship and no external side-effect authority.
4. Request release blockers and the smallest justified corrections; a full rewrite is not mandatory.
5. Validate the returned schema and candidate hash.
6. Coordinator records one disposition per material finding.
7. Integrate accepted corrections and rerun affected deterministic checks.
8. Stop with:
   - `release_status: PASS` when no release-critical change after review remains unverified;
   - `release_status: PENDING` when accepted repair changed a reviewed release-critical contract and a targeted fresh recheck is still needed;
   - `release_status: UNKNOWN` when independence/capability cannot be established;
   - `release_status: FAIL` for unresolved release blocker.

A second independent pass is not automatic. It is justified only by:

- accepted repair changed purpose, authority, required I/O, public schema, action boundary, compatibility, or another release-critical contract;
- first review invalid/incomplete;
- critical conflict remains;
- explicit user request.

Even then, perform a targeted recheck where sufficient rather than recreating the whole loop.

## 5. `FULL_LOOP` — explicit opt-in legacy high-assurance path

Exact sequence:

```text
hidden v1
→ Reviewer 1
→ UPE dispositions and rework
→ published/frozen v2
→ Reviewer 2
→ optional blocker repair
→ optional final review
```

### W0 — freeze mode and budget

```yaml
full_loop_budget:
  max_review_rounds: 3
  max_rework_rounds: 2
  v1_visibility: hidden
  stop_at_done: true
```

### W1 — author hidden v1

Create the complete candidate. Do not expose v1 content in the main answer. Freeze exact candidate content/manifest/hash, contract, evidence, tests, and limits.

### W2 — Reviewer 1

Spawn one fresh reviewer. Pass the frozen bundle, not parent hidden reasoning. The reviewer is proposal-only and cannot mutate candidate/shared state or perform external actions.

### W3 — payload identity

Validate reviewer output and candidate hash. Preserve one exact review payload and use the same bytes/immutable result for visible review and UPE rework. Do not paraphrase one version for the user and another for integration.

### W4 — UPE rework and v2

UPE records `ACCEPT | REJECT | MODIFY` for every material finding, applies accepted repairs, reruns affected checks, freezes v2, and publishes the requested result. Reviewer 1 does not own the final artifact.

### W5 — Reviewer 2

Use a new fresh reviewer by default. Give exact v2, original contract, Reviewer 1 finding IDs, dispositions, and affected test results. Reviewer 2 checks remaining blockers/regressions and estimates whether another bounded repair is justified.

### W6 — optional repair/final review

Repair only a concrete blocker or regression within budget. Final review is optional unless the repaired release-critical contract requires confirmation. Cosmetic churn, theoretical headroom, or preference changes do not trigger it.

## 6. Mode change and interruption

The user may change assurance mode at any point.

- Escalation preserves the latest candidate and begins only the newly required assurance stage.
- Downshift cancels/disregards pending reviewer branches, preserves the latest validated candidate, and never restarts authorship.
- Material user steering invalidates reviews bound to an older candidate hash, not unrelated completed work.

## 7. Independence record

```yaml
review_independence:
  cognitive:
    no_candidate_authorship: true | false | unknown
    fresh_context: true | false | unknown
    hidden_author_reasoning_received: false | true | unknown
  integrity:
    candidate_transport: inline_frozen_copy | immutable_reference | shared_writable_path | unknown
    pre_review_sha256:
    post_review_sha256:
    unchanged: true | false | unknown
  authority:
    candidate_write_authority: none | present | unknown
    external_side_effect_authority: none | present | unknown
  technical_isolation:
    enforcement: host_sandbox | immutable_store | hash_guarded_copy | prompt_only | unknown
    security_grade_isolation_claimed: false
```

Cognitive independence and technical isolation are separate. Never infer a per-child sandbox or tool allowlist from the host label.

## 8. Stop rules

- Do not retry unchanged.
- One invalid review may receive one narrow correction request; otherwise use a different bounded route.
- Scores never override a blocker.
- `FULL_LOOP` cannot exceed its stated budget.
- Passing requested done criteria ends `DIRECT`/`STANDARD` work.
- Passing release criteria ends independent assurance.
- Residual theoretical improvement is not a reason to continue.

## 9. Acceptance

This adapter passes only when:

- mode selection is explicit and stable;
- `AUTO` never selects `FULL_LOOP`;
- `STANDARD` does not invoke reviewer machinery;
- `INDEPENDENT_ONCE` uses one fresh pass by default;
- `FULL_LOOP` occurs only after explicit opt-in and follows the bounded sequence;
- candidate integrity is checked after reviewer work;
- reviewer branches perform no side effects;
- missing reviewer capability affects only selected assurance/release status;
- downshift preserves completed work;
- no review mode substitutes for the requested artifact/state change.
