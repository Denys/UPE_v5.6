# UPE v6.0.0 source map

| Source | Role |
|---|---|
| UPE v5.6.0.4 staged skill and Full Reference | Starting content and behavior baseline. The staged package passed structural validation before the update. |
| Installed v5.6.0.4 copies | Comparison for deployment drift. Both copies included frontmatter metadata rejected by the package validator. |
| [UPE v5.6.0.3 candidate PR](https://github.com/Denys/UPE_v5.6/pull/20) | Precedent for shipping the skill as an isolated candidate package. |
| [OpenAI Codex skills](https://developers.openai.com/codex/skills) | User and repository roots, duplicate names, progressive loading, and invocation. |
| [OpenAI Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md) | Global and project instruction discovery and override behavior. |
| [OpenAI Codex approvals and security](https://developers.openai.com/codex/agent-approvals-security) | Host scope and approval controls. |
| Codex App Server 0.174.0 and selected-path smoke cases | Machine-specific discovery and behavior evidence. See the candidate README for results and scope. |

The installed copies and frozen historical archives remain evidence of their
own versions. The skill source and the software harness have separate package
and validation boundaries.
