# Codex Instructions

At the start of each task, read the [shared agent instructions](~/.local/share/agent-settings-active/AGENTS.md) and apply the linked rules for the current work. Provider and project gates also apply. If the shared file is unavailable, report the missing dependency before work that needs its rules.

## Codex review and delegation

- Read and follow the [review rules](rules/review.md) under `$CODEX_HOME` (default `~/.codex`) after finishing code changes and before committing, pushing, creating an MR/PR, reviewing a branch or MR/PR, presenting an implementation plan for approval, reporting or acting on an incident diagnosis, editing instructions, rules, skills, config or hooks, or executing high-risk work. Follow them when handling findings. If the file cannot be read, report it and pause high-risk execution.
- Read and follow the [subagent rules](rules/subagents.md) under `$CODEX_HOME` (default `~/.codex`) when deciding whether to delegate, assigning work, or verifying subagent results.

## Codex settings

- Keep Codex-specific instruction edits in both the synchronization source (`$CODEX_SETTINGS_CHECKOUT`, default `~/.local/share/codex-settings`) and the installed copy (`$CODEX_HOME`, default `~/.codex`). The background sync skips pulling updates while the source checkout is dirty. Commit and push only when authorized; report that updates are pending while it remains dirty.
