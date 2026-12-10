---
name: prep
description: Prepare a large Codex task when the user explicitly invokes $prep. Resolve material decisions, preflight access, write PLAN.md for /goal, and define how to record progress and produce REPORT.md.
---

# Prepare an unattended goal

## Prepare

1. Establish the requested outcome, scope, authoritative requirements, and verifiable completion checks. Inspect the relevant project instructions and actual state before asking questions. Resolve material decisions with the user in small rounds, using concrete options and a recommended default. Settle routine choices from evidence.
2. Preflight the access needed for the plan through read-only checks when possible. Record what you verified, what still requires user action, and what cannot be checked in advance. Capture explicit approvals already given, with their exact scope, and identify any fresh approvals required during the run.
3. Save PLAN.md under the main project root in .goal/YYYY-MM-DD-slug/. Outside Git, use the workspace. If the project must stay read-only, save the plan in a writable location outside it. Use the same directory for PROGRESS.md and REPORT.md. Keep these operational files out of commits. In Git, if .goal/ is not ignored, use the local exclude file reported by git rev-parse --git-path info/exclude when repository metadata changes are in scope. Otherwise use a writable location outside the repository.
4. Put the goal, completion checklist, decisions, dependencies, checks, access evidence, authorization scope, and blocker policy in PLAN.md. Identify rollback or recovery for state-changing steps when appropriate. Keep the plan self-contained. Include the execution instructions below so a fresh chat can follow them, and give the user a /goal command with the absolute path and an instruction to follow the approved plan. Review the written plan before presenting it for approval when the applicable rules require it. Start the goal only when the user asks.

## Execute an approved PLAN.md

- Verify the plan and initial state, then work through dependencies. Keep PROGRESS.md current with each step's status, evidence, and resources created by the run. Resume from verified state if interrupted.
- Follow project rules and approval gates. When a step needs fresh approval or lacks access, record the exact blocker and continue authorized independent work if the plan permits it. Use the current chat by default. Delegate only when applicable instructions authorize it.
- After an uncertain write, check the target state before retrying. Follow the plan's recovery policy and reconcile in-flight work before an authorized rollback. Clean up only temporary resources created for the run, preserving work products and user changes.
- Write and read back REPORT.md. Mark the result complete only if the completion checks pass. Include results and evidence, blocked or skipped steps, pertinent decisions, and cleanup. Summarize the result in chat.
