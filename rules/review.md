# Review rules

## When independent review is required

Check [trivial changes](~/.local/share/agent-settings-active/rules/review-procedure.md#trivial-changes) first. For qualifying steps, self-review replaces independent review throughout these rules, including when the reviewer is unavailable. For remaining steps, apply the [shared independent review waiver rule](~/.local/share/agent-settings-active/rules/review-procedure.md#independent-review-waiver) before these review requirements. Run the required reviews below for work outside a valid waiver. Apply [risk decisions](~/.local/share/agent-settings-active/rules/review-procedure.md#risk-decisions) to review requests, self-review, fixes and closure. Read all matching sections, including publication checks when applicable.

1. **Local code changes.** Use stage checks and self-review for intermediate work, including isolated risky code. Keep separate pre-action gates. After integrating the whole task in a Git repository and before any commit or push, review the complete task diff, including staged and unstaged changes and task-owned untracked files.
2. **Implementation plans.** Review all implementation plans before presentation and complex technical decisions before acting, including plan mode or a plan the user asked for. A short progress checklist needs no review.
3. **MR or PR creation.** Review the whole branch against its target before creating the MR or PR. Follow the [branch verification procedure](review-publication.md).
4. **Someone else's MR, PR or branch.** When asked in chat to review it, use Claude as a second opinion alongside your own review. Check out the branch in a separate `git worktree` to preserve the user's working tree.
5. **Incident diagnosis.** Have Claude check the proposed root cause against the evidence before presenting it, proposing a fix based on it, or making the fix.
6. **Instruction and configuration edits.** Review changes to `AGENTS.md`, `CLAUDE.md`, rules, skills, configuration or hooks, including files outside Git.
7. **High-risk operations.** Complete independent review before executing production database changes, changes to access permissions, bulk operations, or other work with significant impact or limited rollback options. Review the exact commands or change set, target environment and scope, expected impact, verification steps, and rollback or recovery plan. Reuse an earlier result only if it covered all of these for the operation to be executed. Review again before execution if the commands, change set, or any other reviewed detail changes.

In `codex review` or a `codex exec` invocation started with a review request, review the supplied material yourself without launching another reviewer. A nested reviewer call can create a loop when Claude Code invokes Codex. The independent review requirement for high-risk execution still applies.

## Prepare the review input

- State the scope and give the reviewer enough surrounding context to assess the behavior. Include line-numbered evidence where useful. Exclude secrets and unrelated changes, and follow project restrictions on sending material to a reviewer.
- For local changes, include the scoped staged diff (`git diff --cached`), the scoped unstaged diff (`git diff`), and the paths and contents of task-owned untracked files. Use task-owned paths or hunks and include relevant callers, contracts or tests when the diff alone is insufficient. For a branch use the pinned SHA comparison in [publication checks](review-publication.md), and for a single commit use `git show <SHA>`.
- For code, include relevant check results if available. In the review input, ask for concrete failure scenarios in the real flow, including effects on existing callers and data, partial failures, retries, and typical load where they matter. Each finding should explain the trigger, impact, location, and a possible fix. A test gap should identify a regression the current checks would miss.
- For a plan, include the plan and its constraints. In the review input, ask the reviewer to check how each step's success will be verified and how the plan handles relevant partial failures and recovery. For an incident diagnosis, include the proposed conclusion and supporting evidence. For instructions, include the before/after text and any connected requirements needed to check whether the change preserves them. For a high-risk operation, include all the material required by case 7.
- For ordinary local code, ask the reviewer to confirm full scope coverage, give the total distinct finding count before any filtering (include Low, rare and pre-existing issues even when details are withheld), and flag omissions or discrepancies. For a possible single local fix, request the location, effect and rationale of every additional remark, including Low, to assess harmlessness. Ask for High and Medium findings, impact and likelihood separately, and include the shared [risk decisions](~/.local/share/agent-settings-active/rules/review-procedure.md#risk-decisions) reporting requirements and exceptions.
- Provide any missing context Claude identifies before accepting the review.

## Run the reviewer

Launch the review directly with the local Claude Code CLI from a shell, including inside T3 Code. Follow [reciprocal reviews](~/.local/share/agent-settings-active/rules/review-procedure.md#reciprocal-reviews) for risk, timing and unavailability. Use `claude-opus-5-5`, effort `medium` for ordinary and `high` for risky work, through the Claude subscription. The command below disables tools with `--tools ''`. T3's delegated Claude provider options do not control this launch.

From the temporary review directory outside Git, locate the CLI with `command -v claude`. If it is missing from the agent's PATH, check in the user's normal interactive login shell (for example, `"$SHELL" -lic 'command -v claude'`). If the check reports an alias or function, resolve it to the Claude Code executable. If the CLI is found only in that shell, use that shell for the remaining checks and the review command. In the shell that will launch the review, run `claude auth status`, confirm subscription authentication, and check that API credentials or alternate provider settings do not override it. Never launch Codex to review its own work.

Send the redacted task-scoped input through the Claude Code CLI channel above (`--tools ''`) under the standing authorization in the shared Reviewer access rule (`~/.local/share/agent-settings-active/rules/review-procedure.md`), without asking the user for permission unless an explicit project or data rule prohibits the transfer.

Once CLI authentication is confirmed and no explicit project or data rule bars the transfer, save the prepared input at an absolute path in `review_input` and run the review command from the temporary review directory:

```sh
# Set review_effort to medium (ordinary) or high (risky) after classification.
case "$review_effort" in medium|high) ;; *) exit 2 ;; esac
# Set review_deadline once at first launch to $(($(date +%s) + 300)).
# Supply that same recorded Unix timestamp on every attempt.
case "${review_deadline-}" in ''|*[!0-9]*|0*) exit 2 ;; esac
[ "${#review_deadline}" -eq 10 ] || exit 2
remaining=$((review_deadline - $(date +%s)))
[ "$remaining" -gt 1 ] && [ "$remaining" -le 300 ] || exit 124
review_output=$(mktemp ./answer.XXXXXXXX) || exit 2
review_status=0
/usr/bin/timeout -s KILL "$((remaining - 1))" claude -p --safe-mode --strict-mcp-config --tools '' --no-session-persistence \
  --model claude-opus-5-5 --effort "$review_effort" \
  'Review the supplied material. For ordinary local code, confirm full scope coverage, give the total distinct finding count before any filtering (include Low, rare and pre-existing issues even when details are withheld), and flag omissions or discrepancies. If there is exactly one actionable defect, also give the location, effect and rationale of every other remark, including Low, so its harmlessness can be verified. Report concrete High and Medium findings in the requested flow, including credible serious harm, shared or PROD data loss or corruption, or personal exposure at any rating, each with file:line where applicable and a fix. Flag missing context that prevents review.' \
  < "$review_input" > "$review_output" || review_status=$?
printf 'Review status %s, private answer %s\n' "$review_status" "$review_output"
exit "$review_status"
```

Apply the shared [review deadline](~/.local/share/agent-settings-active/rules/review-procedure.md#review-deadline) to every round. Run the block in a subshell. Keep the session available, yield by 180 seconds and bound each wait by the remaining budget. Use equivalent process-group supervision if this timeout command is unavailable. Read the fresh answer privately. Claude with tools disabled may emit nothing before completion. On timeout (including a deadline kill), use any available text only as leads and proceed under unavailability. Require successful exit and a complete, timely review for coverage. Correct invocation errors within the same budget without switching reviewers.

Establish CLI unavailability from the shell checks above or an actual review attempt. Causes include a missing command, failed or non-subscription login, a usage limit, an unavailable model, timeout, or exit without a review result. Report the failed check or invocation and its observed outcome. If the shell itself is unavailable or denies the command, name the missing capability or report the denial. Continue permitted local work and report which review is pending. For work outside a valid waiver, wait for the required independent review before high-risk execution, committing, pushing, opening an MR/PR, or installing or syncing instructions, configuration or hooks to their active location. Apply the shared unavailability rule, including its labelled self-review exception only for ordinary local code completion. Do not substitute another model or agent.

## Keep the reviewed material pinned

- For Git work, record `git status --porcelain -uall` before and after each review. For local changes, hash the scoped staged and unstaged diffs separately and record the paths and hashes of task-owned untracked files before and after review. For files outside Git, record their hashes before and after review.
- If a hunk-scoped hash changes, compare the reviewed hunks by content to account for unrelated edits in the same file. Continue through unrelated workspace changes. If the reviewed material changes during review, stop and tell the user.
- Keep the reviewed patches and file contents available for commit and push verification. Include any verified [single local fix](~/.local/share/agent-settings-active/rules/review-procedure.md#single-local-fix) and the verified second-round fixes recorded under “Resolve findings and close the review” when comparing the final material.

Before commit, push or opening an MR/PR, read and apply [publication checks](review-publication.md). Hold publication if unavailable.

## Resolve findings and close the review

- Before triage, fixes or risk acceptance apply [risk decisions](~/.local/share/agent-settings-active/rules/review-procedure.md#risk-decisions). Verify each finding against the code or evidence. Briefly explain rejected findings. Report pre-existing problems outside the touched behavior and leave their fixes outside the task unless authorized.
- For a confirmed problem, identify the behavior that must hold and check the affected callers, modes and failure paths within scope for the same cause. Prefer a shared fix where those paths already converge. Add a regression check when needed to catch a failure that existing checks would miss.
- Fix authorized actionable findings before round two completes. Prefer removing the cause or reusing an existing mechanism before adding one. Recheck the affected paths and record accepted, rejected and pre-existing findings. After two completed rounds, apply the shared review procedure for residual risk before deciding on further edits. Carry unresolved findings into any required second-round request and keep the affected action on hold until review closes. If no second round is required, resolve remaining findings under shared risk decisions. Escalate unresolved confirmed High findings. Disclose nonblocking limitations without asking for acceptance.
- After an instruction or plan edit, re-read the whole affected section and check related requirements and exceptions for consistency.
- Adopt the shared harmless-remarks exception for a single local fix. Leave harmless optional Low suggestions unchanged on ordinary work. Run at most two rounds per review item by default. If round one requires no fix, close the review once findings are resolved. If it requires fixes, run round two on those fixes and their affected paths unless the shared [single local fix](~/.local/share/agent-settings-active/rules/review-procedure.md#single-local-fix) exception is present and fully satisfied. Record and report the qualifying evidence. Include the first round's findings, their dispositions and the updated evidence.
- Subject to [risk decisions](~/.local/share/agent-settings-active/rules/review-procedure.md#risk-decisions), apply [shared rounds and coverage](~/.local/share/agent-settings-active/rules/review-procedure.md#review-steps) after round two. Do not change ordinary Medium or lower findings in ways that trigger a third round. Preserve the final patch and checks for covered narrow fixes. Treat materially expanded work as a new item. Further rounds on the same item require a user request.
- Any change to the exact high-risk operation or the case 7 material after the last completed round requires completed independent review or a new waiver for the changed operation before execution. If two rounds have already run and review is still required, hold execution and ask the user to authorize another round. Apply the shared residual-risk rule once the required coverage is established. Running tests or loading a skill alone does not satisfy an independent review requirement.
