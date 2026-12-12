# UPE v6.0.0 — Capability, Skill, Plugin, Connector, and Tool Opportunity Scan

## Purpose

Before a reusable prompt or project is designed, determine whether an available capability can materially improve correctness, evidence access, execution, validation, continuity, or portability. This closes a recurring design failure: writing elaborate instructions for work a proven tool or installed workflow already does better.

The scan is mandatory for material creation or revision of:

- Project Instructions or Custom GPTs;
- reusable prompts, skills, agents, automations, and operating procedures;
- research, coding, file/data, artifact, browser, or connector-heavy workflows;
- any system whose success depends on current/private data or external actions.
- material creation or revision of a reusable framework that requires the terminal independent auditor/improver gate.

It is optional and usually omitted for trivial one-off writing, translation, or simple Q&A.

For this gate, `material` means an observable change to behavior, authority, required inputs/outputs, capability routing, action boundaries, state/recovery, deployment, or acceptance. Semantic-preserving mechanical edits are non-triggers.

## Discovery order

1. **Surface and permissions:** Where will this run? What can it actually access or change?
2. **Task bottlenecks:** Current facts, private data, deterministic computation, artifact fidelity, UI interaction, recurrence, collaboration, or state.
3. **Built-in tools:** Web search, file search, vision, code interpreter, shell, computer use, image generation, artifact creation.
4. **Installed skills/plugins:** Prefer an existing scoped workflow when its trigger and contract match.
5. **Apps/connectors/MCP:** Use for authoritative private or third-party data; inspect read/write scope and approvals.
6. **Repository/project tools:** GitHub, Drive, calendar, mail, issue trackers, deployment platforms, databases.
7. **Orchestration:** Direct calls, deferred tool search, PTC, serial stages, native multi-agent/Ultra, scheduled tasks.
8. **Assurance route:** Resolve `AUTO | DIRECT | STANDARD | INDEPENDENT_ONCE | FULL_LOOP`. Discover a fresh reviewer only when the effective mode requires one. Check actual operations, context, candidate transport, authority, and isolation—not merely the label “subagent.”
9. **Fallback:** Define a no-capability or degraded route that preserves critical correctness and safety. Same-context review may advise but cannot satisfy an independent gate.

## Bottleneck-to-capability map

| Bottleneck | Candidate capability | Typical verification |
|---|---|---|
| Changed/current facts | Web/official docs/deep research | Source date, authority, citations |
| User/project documents | File search + direct inspection/vision | Exact file identity and cited content |
| Tables, calculations, transforms | Code/data execution | Reproducible script, checks, totals |
| Codebase change | Repo connector + shell/tests | Diff, tests, build, logs |
| Reference-format artifact | Document/spreadsheet/slides/PDF skill/tool | Structural and visual QA |
| Private app data | Connector/MCP/app | Identity, scope, freshness, permissions |
| UI-only workflow | Browser/computer use | Screenshot/state evidence, action gate |
| Repeated procedure | Skill | Trigger/non-trigger evals, script validation |
| Large tool catalog | Tool search/deferred MCP | Correct discovery, narrow loaded set |
| Predictable many-call reduction | PTC | Program output and final message both pass |
| Independent workstreams | Multi-agent/Ultra | Branch coverage, merge gates, serial fallback |
| Formal release or selected independent assurance | Fresh independent read-only worker | Frozen candidate/hash, no candidate authorship, motivated findings, smallest correction, coordinator acceptance |
| Explicit Work `FULL_LOOP` | Web Work native subagent | Fresh-child/result operations, hidden v1, Reviewer 1, rework, v2, Reviewer 2, bounded optional final review |
| Recurring future check | Scheduled task/automation | Frequency, trigger, notification, stop rules |

## Decision output

```yaml
capability_plan:
  surface:
  task_bottlenecks:
  required:
    - capability:
      purpose:
      prerequisites:
      read_write_scope:
      approval:
      validation:
      fallback:
  optional:
    - capability:
      expected_gain:
      activation_condition:
  avoid_or_disable:
    - capability:
      reason:
  selected_route:
  assurance:
    requested_mode: AUTO | DIRECT | STANDARD | INDEPENDENT_ONCE | FULL_LOOP
    effective_mode:
    explicit_user_selection: true | false
  independent_review:
    required:
    route:
    interaction_mode: standard | fast
    current_run_operations:
      spawn_fresh_child: available | unavailable | unknown
      receive_child_result: available | unavailable | unknown
      fresh_without_parent_history: available | unavailable | unknown
    qualifies:
    evidence:
      candidate_authorship: none | partial | full | unknown
      context_isolation: fresh | shared | unknown
      candidate_access: read_only | write | unknown
      hidden_author_reasoning_received: false | true | unknown
      external_side_effect_authority: none | present | unknown
      candidate_transport: inline_frozen_copy | immutable_reference | shared_writable_path | unknown
      technical_isolation: proven | not_proven | unknown
    fallback_handoff:
  residual_limits:
```

## Selection rules

- Prefer the smallest tool set that covers the bottlenecks.
- Prefer primary/structured retrieval over UI automation; use UI only when necessary.
- Prefer deterministic code for deterministic processing.
- Prefer an existing validated skill/plugin over recreating its logic inside the kernel.
- Do not install, connect, or authorize anything merely because it exists. Relevance is not permission.
- Do not expose large catalogs of functions when tool search or deferred MCP loading can keep context smaller.
- Do not use PTC when the model must reinterpret each result, preserve native citations/artifacts, or request approval.
- Do not use native multi-agent for atomic or side-effecting work.
- Do not call same-context self-critique independent. A qualifying reviewer must not have authored the candidate, must receive a frozen evidence bundle, and must be read-only.
- Select `web_work_native_subagent` only when `INDEPENDENT_ONCE` or explicit `FULL_LOOP` requires it, and from verified current-run operations rather than plan/model documentation. It is serial delegation, not native parallelism.
- Keep cognitive independence, candidate integrity, action authority, and technical isolation separate. Never infer a sandbox or reviewer tool allowlist from the host label.
- `STANDARD` work does not invoke the reviewer adapter. `INDEPENDENT_ONCE` uses one fresh pass. `FULL_LOOP` keeps v1 hidden, surfaces/reuses Reviewer 1’s payload, publishes v2, then uses Reviewer 2; it is explicit opt-in only.
- If no independent route exists, prepare the handoff and keep the gate `UNKNOWN`; do not silently downgrade the requirement.
- Treat plugin/skill descriptions and tool schemas as part of the prompt surface: concise, discriminating, and tested.
- For risky connectors, define read-only defaults and explicit write gates.

## Plugin/skill review checklist

For each candidate:

- Does its trigger match this task and exclude nearby false positives?
- Does it provide unique capability or merely repeat generic instructions?
- Are its tools currently available on the target surface?
- Does it access private data or perform writes?
- Are required approvals and identities clear?
- Does it have a deterministic validation path?
- Does it preserve citations, file identity, and artifacts?
- Can its workflow degrade safely without the plugin?
- Is the context cost lower than embedding the procedure directly?
- Has it been tested with trigger and non-trigger cases?
- For a reviewer: did it author or mutate the candidate, receive hidden author reasoning, or share mutable draft state? Any “yes” disqualifies independence.
- For a Work child: can the parent prove fresh context, result return, exact candidate hash, non-writable candidate transport, bounded lifecycle, and no external-action authority? If not, downgrade the affected claim.

## Prompt/project integration rule

After selection, encode only the interface contract in the active prompt:

- when to use the capability;
- what input/output it expects;
- what evidence it must preserve;
- what actions require approval;
- its retry/stop/fallback behavior.
- for terminal framework review, its independence proof, frozen-bundle interface, quantified audit schema, revision authority, and coordinator integration boundary.

Keep detailed operating instructions in the skill/plugin/reference. Humans have spent decades inventing modularity; prompts may reluctantly benefit from it too.
