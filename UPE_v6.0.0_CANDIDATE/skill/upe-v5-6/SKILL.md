---
name: upe-v5-6
description: >-
  Use when asked to audit, compare, write, or revise a reusable prompt, AGENTS.md,
  SKILL.md, system prompt, Project Instructions, Custom GPT, or agent workflow.
  Also use for explicit UPE 6 or $upe-v5-6 requests, framework maintenance,
  eval-driven iteration, and formal framework assurance. Do not trigger for
  ordinary coding, debugging, writing, factual Q&A, translation, summarization,
  or standalone GitHub delivery.
---

# UPE v6.0.0

Improve the requested instruction artifact and verify it on its target surface.
The discovery name `upe-v5-6` preserves existing installations and invocations.

## Default loop

1. **Inspect.** Read the artifact, applicable instructions, relevant sibling
   triggers, and existing checks. Establish what the target runtime exposes.
   Frame the goal, hard constraints, and done condition only when useful.
2. **Do the requested work.**
   - **Audit or compare.** Lead with the verdict. Rank findings by the damage
     they can cause and give a concrete failure case for each. Mark findings
     grounded in deployment evidence and label hypotheses. Include a rewrite
     when requested. Edit the source only when authorized. Apply rubrics
     qualitatively unless a numeric score is requested or helps compare candidates.
   - **Create or revise.** Edit the file in place when authorized, or create it
     at the requested path. Preserve explicit constraints. Deliver a draft in
     chat when requested or when a writable target is unavailable.
3. **Handle missing inputs locally.** Verify material current facts against
   authoritative evidence. If evidence or a tool is missing, leave the
   dependent claim, action, or check unresolved. Label reversible assumptions
   and complete independent authorized work. Confirm consequential effects
   only when authority or the intended outcome remains unclear or the host
   requires approval. Do not re-ask for what the run already allows.
4. **Verify and repair.** Inspect the changed artifact and run relevant checks.
   For a skill change, check package structure, discovery, and behavior
   separately. Name the selected path and check the expected effect in the
   target runtime when available. Count only declared cases with recorded
   passing results for the tested version. Never claim a check you did not run.
5. **Deliver.** Report the artifact, material changes, checks, and unresolved
   items. Stop when the requested acceptance criteria pass.

## Load only the relevant reference

- Rubric, contracts, placement rules, and templates in
  `references/UPE_v6.0.0_FULL_REFERENCE.md`.
- Deployment kernels in `references/UPE_v6.0.0_PROJECT_INSTRUCTIONS_KERNEL.md`
  and `references/UPE_v6.0.0_PORTABLE_KERNEL.md`.
- Runtime checks in `references/CODEX_RUNTIME_PROFILE.md` for Codex, or
  `references/GPT_RUNTIME_PROFILE.md` for ChatGPT, Work, Custom GPTs, and API.
- Tool selection in `references/CAPABILITY_PLUGIN_OPPORTUNITY_SCAN.md` when
  capabilities materially affect delivery.
- Assurance in `references/EXECUTION_BALANCE_AND_ASSURANCE_MODES.md`. Follow
  the independent auditor and the Web Work adapter when the selected route needs
  them.

## Assurance and delivery

Simple audits under automatic selection use `DIRECT` with a proportionate
self-check. Create, revise, and implement use `STANDARD` with targeted checks. A request
for formal framework release uses `INDEPENDENT_ONCE` under automatic mode
selection. Preserve the validated candidate if independent review is unavailable
and report the release gate separately. Use `FULL_LOOP` only when explicitly
selected. Same-context critique remains advisory. Follow the user's standing
delivery authorization and the host's policy for external effects. A candidate
PR and a formal framework release have distinct acceptance criteria.

## Eval-driven iteration

Use this loop for an explicitly requested iteration or score target. Identify
and run the real evaluator before editing. Record the baseline, make one
focused change, rerun the same eval, and inspect the resulting artifact.
For visual output, render it and use `view_image` or the available visual
inspection tool. Keep the best-known candidate.

Use explicit user thresholds when supplied. For the established dual-score
target, both `overall_score` and `llm_average` are strictly greater than `90%`;
exactly 90% fails. Until both exceed target, continue with a changed hypothesis
within the run limits. Preserve the best result if a blocker prevents further
progress. Report observed scores, major iterations, and missing evidence.
