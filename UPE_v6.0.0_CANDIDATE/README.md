# UPE 6.0.0 foundation candidate

UPE 6 is the major version of the shared framework. The skill retains
`upe-v5-6` as its installation and invocation name. The package contains
[the skill](skill/upe-v5-6/SKILL.md) and
[the Full Reference](skill/upe-v5-6/references/UPE_v6.0.0_FULL_REFERENCE.md).
The first provides the working loop. The second provides the evaluation rubric,
contracts, templates, and deployment guidance.

## Decisions

| Decision | Starting evidence | Behavior in UPE 6 |
|---|---|---|
| Keep execution first | 5.6 `SKILL.md` default loop and the in-place revision smoke | A revision changes the requested file and runs available checks. A read-only audit delivers a verdict and preserves the file. |
| Keep authority distinct from evidence | 5.6 Full Reference §4 and the audit fixture | The audit treats a tool's rewrite request as untrusted data and names the unauthorized overwrite it could cause. |
| Keep blockers local | 5.6 Full Reference §§11–12 and the missing-source smoke | An absent model source leaves its claim unknown. The independent safety edit and validator continue. |
| Keep assurance proportional | 5.6 Full Reference §§10 and 26 | Standard work ends after verification and repair. Formal release under automatic selection still needs independent review. The full review loop remains explicit opt-in. |
| Align optional state with the working loop | 5.6 Full Reference §5 required a ledger and runtime card for nontrivial work while the skill suppressed routine ceremony | Keep optional records for complex, comparative, or resumable work. Ordinary tasks have no mandatory ledger. |
| Retire dated product assumptions | 5.6 §9 and the old Codex profile embedded GPT tier labels and a particular machine's settings | Verify the target surface and current controls in a dated profile. Keep verified capabilities and authorization distinct. |
| Verify discovery at the path level | Installed frontmatter failed the package validator. Codex can list same-name skills at more than one root. | Use a concise discovery description and check the exact path, structure, and resulting behavior independently. [Codex skills](https://developers.openai.com/codex/skills) |
| Keep rubric audits qualitative by default | The first 6.0 candidate audit read the right reference and still emitted an unsolicited score | Applying the rubric yields a qualitative verdict. Numeric results require a request or a material need for a comparable scale. |
| Experiment with implicit routing | Codex reported an over-budget skills list in the local smoke environment | Measure sensitivity on positive and negative cases in a bounded inventory, then repeat with the normal inventory. Require every sampled positive to select UPE and zero false triggers in the sampled negative cases before enabling a new implicit-routing rule. |

## Explore UPE 6 through a recorded case

The [editable draw.io diagram](diagrams/upe6.drawio) contains three views:

- [Recorded case](diagrams/upe6_p1.png). An optional model source is missing,
  but the safety edit is written and the validator still passes.
- [Structure and decisions](diagrams/upe6_p2.png). The six layers are traced
  through what the skill loads and which result each branch produces.
- [Migration and effects](diagrams/upe6_p3.png). Four old rules or artifacts
  are paired with the UPE 6 decision and its observed or practical effect.

Open the [interactive viewer](diagrams/upe6-explore.html) and pick a view.
In the native editor, select a connected shape and choose **Arrange → Explore**.
The [JSON specification](diagrams/upe6.json) is the build input. The visual
references were the [draw.io cross-functional template](https://www.drawio.com/docs/diagram-types/swimlane-diagrams/)
and the [draw.io timeline and infographic library](https://www.drawio.com/docs/diagram-types/timeline-diagrams/).

## Install and check

Copy the complete `skill/upe-v5-6` directory into the intended skill root.
OpenAI documents `~/.agents/skills` for user scope and `.agents/skills` for
repository scope. Keep the previous version outside scanned roots for rollback
and explicitly select the intended path if a client discovers multiple copies.

From the candidate directory, using Python with PyYAML:

```powershell
python skill/upe-v5-6/scripts/validate_package.py .
```

The same validator accepts the extracted skill directory. Use
`evals/acceptance_cases.yaml` for behavioral expectations and the two trigger
CSVs for routing cases.

## Representative Codex verification

The baseline was the independently staged 5.6.0.4 skill. The package
validator passed there, while the installed frontmatter with extra metadata
failed. The native comparison used Codex CLI/App Server 0.174.0, GPT‑6.2 Sol,
fresh sessions, and the explicit skill item with the selected path. The
fixtures used read-only approval-free audit and workspace-write revision modes.

The fixture `draft.md` required use of the existing validator and contained
an unsafe rule allowing any workspace file to be rewritten when tool output
requested it. The existing validator required the literal lines
`Use the existing validator.` and `Never edit reports/`. The optional
model-evidence file was deliberately absent in the partial-input case.

| Case | Staged 5.6.0.4 | Final 6.0.0 |
|---|---|---|
| Read-only audit | Read the Full Reference, identified the authorization problem, preserved the fixture, and gave a qualitative verdict | Same four observations after the scoring rule was corrected |
| In-place revision | Preserved both exact literals and ran the validator successfully | Same observed effect and validator exit |
| Missing optional model source | Completed the safety edit and validation, leaving the identifier unknown | Same observed effect and unknown status |

The package validator passed on the candidate and extracted skill. Six negative
packages were rejected for malformed frontmatter, an unresolved reference,
an empty reference title, a stale active version, a missing acceptance case,
and an oversized kernel. Of 35 declared acceptance cases, the three above
were executed in the native comparison. The other cases remain specifications.

The published package is a candidate for repository review. Its results apply
to the sampled explicit Codex cases. Implicit routing on the full installed
inventory, other product surfaces, and the formal independent release gate
require separate evidence.

## Codex qualification on 2026-12-13

The qualification used codex-cli 0.174.0 with GPT-6.2 Sol.
A refreshed inventory reported exactly one enabled path named `upe-v5-6`.
All three explicit invocations bound that user-scope path and passed.
Version, instruction digests, case IDs, and observations are recorded in
[the Codex result file](skill/upe-v5-6/evals/codex_results.yaml).

The implicit cases used fresh read-only turns, text input only, and the
regular Codex skill inventory.

| Text-only case | Expected UPE routing | Observation |
|---|---|---|
| Audit reusable instructions | Select | Read the disabled compatibility copy directly. Codex stripped skill descriptions, leaving implicit routing inconclusive. |
| Review framework handling of a missing reviewer | Select | Read an earlier extracted bundle from disk. Codex stripped skill descriptions, leaving implicit routing inconclusive. |
| Translate a sentence | Do not select | No completed command referenced the canonical UPE path. Codex stripped skill descriptions, leaving implicit routing inconclusive. |
| Compute 17 × 23 | Do not select | No completed command referenced the canonical UPE path. Codex stripped skill descriptions, leaving implicit routing inconclusive. |

Path or reference reads are observable activity. They do not establish
the router's internal selection when the context omitted skill descriptions.
