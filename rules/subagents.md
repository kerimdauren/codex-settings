# Working with subagents

## When to delegate

These rules authorize bounded delegation within the current chat when the tools are available and the active session and project instructions allow it. The main agent owns the outcome, user communication, approvals, and final verification.

Read and apply [shared delegation](~/.local/share/agent-settings-active/rules/delegation.md) for task selection, model and effort inheritance, restrictions, briefs, ownership, reporting and verification. Keep the requested role and report unavailable capabilities. Use only the reviewer specified in [review rules](review.md) for independent review.

- Once scope is settled, parallelize independent changes or checks only when the shared time-saving test passes. Keep short, sequential or context-heavy tasks here. Use separate worktrees for parallel branches or when a shared working tree would mix changes.
- Use subject-specific read-only lookups for costly conclusions. Tell editing delegates that others may be working in the repository, to preserve their edits and to report conflicts or scope expansion before proceeding.
- Use bounded waits and check current state before retrying. After verification, close finished agents when supported and release task-owned temporary resources under shared workspace rules. Preserve evidence still in use.

## Keep the current chat responsible

Use subagents for work inside the current chat. Create a separate user-owned chat only when the user explicitly asks for one. Keep CI, rollout, and other completion monitoring in the owning chat with bounded checks and follow through until the requested condition is met. Follow project approvals at each stage.
