# UPE v6.0.0 GPT runtime profile

This adapter applies to ChatGPT, Work, Custom GPTs, and API integrations.
Use [current model documentation](https://developers.openai.com/api/docs/models)
for API identifiers and capabilities, and the
[ChatGPT and Codex changelog](https://learn.chatgpt.com/docs/changelog)
for product rollout evidence. Check the actual surface and account before
encoding availability or controls. See `CODEX_RUNTIME_PROFILE.md` for Codex.

## Probe the target surface

- Record product/surface, model or snapshot if disclosed, supported reasoning
  settings, tool access, permissions, usable context and output limits, and
  whether the artifact can be edited and verified there.
- Keep model identity, reasoning effort, orchestration, plan access, and
  authority for external actions as distinct fields. An unavailable value
  stays unknown and affects only the choice that depends on it.
- Use a minimal representative call or UI smoke when the task depends on a
  tool or setting. A docs link supports product capability. An observed
  invocation supports availability in the tested environment.

## Port instructions and verify

- Preserve user constraints, output contracts, evidence and file identity,
  action boundaries, and acceptance criteria. Keep official facts and
  target-specific settings in this adapter or the project's runtime notes.
- Use the shortest instruction set that preserves these invariants. Load
  examples and rubrics for tasks that need them. Choose stronger reasoning
  or parallel coordination when a representative test justifies the cost.
- Hold task inputs and acceptance checks constant when comparing models or
  prompts. Report the surface, model, tool path, cases, and residual unknowns.
  Treat parity across surfaces as a verification result.
- Use `WEB_WORK_NATIVE_SUBAGENT_ADAPTER.md` for the bounded optional review
  procedure when the run exposes the required capabilities. Verify context
  freshness, frozen evidence, and read-only scope before claiming independence.

Candidate experiments belong in evals or release notes. Keep model-specific
conclusions outside the shared kernel until the relevant behavior is observed.
