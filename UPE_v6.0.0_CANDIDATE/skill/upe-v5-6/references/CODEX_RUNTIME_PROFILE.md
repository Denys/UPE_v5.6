# UPE v6.0.0 Codex runtime profile

Reviewed 2026-12-12 against OpenAI's
[agent skills guide](https://developers.openai.com/codex/skills),
[AGENTS.md guide](https://developers.openai.com/codex/guides/agents-md), and
[approvals and security guide](https://developers.openai.com/codex/agent-approvals-security).

## Instruction and capability checks

- Inspect the active instruction chain. Codex considers the global override
  before the global default and walks applicable project directories from the
  root to the working directory. A nearer project override has precedence
  within project scope. Keep task-specific instructions in the active request.
- Derive sandbox, approval, tool access, and write scope from the current
  session. Honor already granted authorization. If a host denies a
  material operation, continue the authorized independent work.
- Verify product claims in official documentation and check exposed capabilities
  against local evidence. A documented feature can be absent in this session.
- For selected independent review, use a fresh read-only Codex context given a
  frozen candidate and evidence. Verify authorship, scope, and transport.
  Separate process, stronger model, or same-context role switch alone provides
  insufficient evidence of independence.

## Package discovery and verification

1. Put the complete skill in `~/.agents/skills/upe-v5-6/` for user scope, or
   `.agents/skills/upe-v5-6/` for repository scope. A client may also list
   legacy copies. Check the effective path instead of assuming a name is unique.
2. Run `python scripts/validate_package.py .` from the skill root. It checks
   package content. Discovery requires a fresh or refreshed skill list.
3. Find the exact skill path in the picker or a skill-list response. Codex
   can list multiple same-name skills. Within the chosen client, bind the
   intended skill explicitly by name and path when duplicate roots exist.
4. Invoke the skill against a concrete task. Verify the observable effect,
   selected path where exposed, and reference reads when the task needs them.
   An implicit trigger needs a separate behavioral case. Name availability,
   explicit invocation, and implicit routing as separate checks.
5. If a duplicate or stale copy is listed, inspect its root and version before
   modifying it. Preserve a rollback copy outside scanned skill roots.

Use `GPT_RUNTIME_PROFILE.md` for decisions specific to ChatGPT, Work, Custom
GPTs, or the API.
