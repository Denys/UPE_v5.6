# UPE v6.0.0 — Execution Balance and Selectable Assurance Policy

## Purpose

Correct the failure mode where a framework designed to prevent unsupported work made review, gating, and handoff easier to complete than the requested work itself.

The correction is not “less safety.” It separates:

1. candidate creation/implementation;
2. proportionate validation;
3. independent assurance;
4. formal release.

## 1. Requested-effect completion

| Effect | Terminal evidence |
|---|---|
| `ANSWER` | answer exists and material claims are supported |
| `REVIEW` | inspected object, findings, evidence, verdict |
| `DIAGNOSE` | discriminating checks and bounded supported cause |
| `CREATE` | complete artifact plus relevant validation |
| `REVISE` | revised artifact/diff plus relevant validation |
| `IMPLEMENT` | actual in-scope state/source change plus relevant validation |
| `FORMAL_RELEASE` | release candidate plus the assurance selected for release |
| `EXTERNAL_ACTION` | matching authority, executed effect, reconciliation evidence |

For `CREATE`, `REVISE`, and `IMPLEMENT`:

```text
COMPLETE
= requested artifact/state change exists
+ relevant validation
OR verified NO_CHANGE_REQUIRED
```

Review-only output is completion only when the requested effect is `REVIEW` or execution is genuinely unavailable and the result is honestly partial/handoff/blocked.

## 2. Assurance modes

Resolve once at startup:

```yaml
assurance_mode: AUTO | DIRECT | STANDARD | INDEPENDENT_ONCE | FULL_LOOP
```

An explicit user choice governs. Without one, `AUTO` maps:

| Requested effect | Effective mode |
|---|---|
| simple `ANSWER/REVIEW/DIAGNOSE` | `DIRECT` |
| `CREATE/REVISE/IMPLEMENT` | `STANDARD` |
| `FORMAL_RELEASE` | `INDEPENDENT_ONCE` |

`AUTO` never selects `FULL_LOOP`.

### `DIRECT`

Execute the requested effect and perform a small proportionate self-check.

### `STANDARD`

Execute, run deterministic/relevant validation, repair concrete failed deltas, then stop at done. No dedicated reviewer by default.

### `INDEPENDENT_ONCE`

After the candidate is complete, obtain one fresh read-only reviewer, disposition material findings, integrate accepted corrections, and rerun affected checks. A further independent pass is conditional, not automatic.

### `FULL_LOOP`

Explicit opt-in only:

```text
hidden v1
→ Reviewer 1
→ rework
→ v2
→ Reviewer 2
→ optional repair
→ optional final review
```

Use bounded rounds and allow user downshift without discarding the latest valid candidate.

## 3. Why the old workflow stalled

The old system combined “material framework change” with “formal release.” Once combined, every correction created a new candidate; the new candidate justified another review; the review created more corrections; missing reviewer evidence could block the whole workflow. The process generated legitimate artifacts, but its state machine rewarded continued review instead of convergence.

This patch changes the dependency graph:

```text
candidate work ───────────────→ task_outcome
        │
        └─ selected assurance → release_status
```

A release problem cannot erase completed candidate work.

## 4. Blocker locality

- Missing optional evidence blocks only claims requiring it.
- Missing hardware blocks physical validation, not portable implementation/host tests.
- Missing reviewer blocks the selected independent assurance/release claim, not candidate work.
- Missing write authority blocks the write, not local patch preparation.
- One failed criterion affects only acceptance objects containing that criterion.

Global `BLOCKED` is valid only when no safe bounded required work can progress.

## 5. Review budget and stop rules

- One proportionate verification pass is default.
- `INDEPENDENT_ONCE` means one fresh pass by default.
- A further pass requires a repaired release-critical contract, invalid review, unresolved critical conflict, or explicit user request.
- `FULL_LOOP` max: three review rounds and two rework rounds.
- Potential headroom, score improvement, or cosmetic preference does not trigger another cycle.
- Reviewers propose bounded corrections; they do not automatically rewrite the entire artifact.
- Passing requested done criteria ends the run.

## 6. Candidate versus release

```yaml
task_outcome: COMPLETE | COMPLETE_WITH_GAPS | CONTINUE | HANDOFF_REQUIRED | APPROVAL_REQUIRED | BLOCKED | CANCELLED
release_status: NOT_REQUESTED | PENDING | PASS | FAIL | UNKNOWN
```

Examples:

- completed candidate, no release requested: `COMPLETE / NOT_REQUESTED`;
- completed candidate, reviewer unavailable: `COMPLETE / UNKNOWN`;
- formal release review finds blocker: candidate preserved, `release_status: FAIL`;
- explicit `STANDARD` despite release intent: validated candidate delivered, release remains `PENDING`/`UNKNOWN`.

## 7. Governance non-propagation

Before copying a UPE control into a generated framework require:

1. target-domain failure mode;
2. matching failure cost;
3. executable deployment surface;
4. validation path;
5. justified context/latency cost.

Do not copy terminal audit, multi-review loops, hashes, state machines, branches, manifests, or scoring into ordinary domain instructions merely because UPE used them during authoring.

Generated implementation frameworks should normally express the domain loop directly:

```text
inspect -> decide -> edit/implement -> test -> repair -> report
```

## 8. Anti-overcompensation

Execution primacy does not permit:

- editing without inspecting the authoritative object;
- claiming unexecuted tests/effects;
- bypassing explicit external-action approval;
- converting insufficient evidence to pass;
- publishing a formal release without its selected assurance;
- ignoring destructive/high-impact risk;
- continuing after done merely to look thorough.

Explicit `IMPLEMENT` authorizes in-scope reversible edits and safe local validation. Commit, push, PR, release, deploy, dependency, destructive, public, production, or other external effects remain separately authorized.

## 9. Acceptance dimensions

When formal scoring is useful:

1. requested-effect fidelity;
2. execution completion/workflow viability;
3. capability/platform realism;
4. source/file integrity;
5. output contract/completeness;
6. assurance proportionality/acceptance;
7. tool/plugin selection/fallback;
8. action safety/authorization;
9. continuity/recovery proportionality;
10. efficiency/usability.

A high review score cannot compensate for a missing requested artifact or implementation.
