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
3. Before qualifying discovery, refresh the normal skill inventory and verify
   exactly one enabled `upe-v5-6` path. Confirm that the selected file identifies
   UPE 6. While duplicates remain, bind the intended skill explicitly by name
   and path. Codex supports disabling individual copies by exact path in
   `[[skills.config]]`. Keep a rollback before changing the local installation.
4. In a fresh session, invoke that path against a concrete task and verify the
   result and any reference reads. Record this as explicit invocation evidence.
5. Measure implicit routing separately under the normal inventory with fresh
   positive and negative cases and text input only. Record the selected path
   when observable. If the runtime strips descriptions or the path evidence
   is unavailable, mark the implicit result inconclusive and give the reason.

Use `GPT_RUNTIME_PROFILE.md` for decisions specific to ChatGPT, Work, Custom
GPTs, or the API.
