# Publication checks

### Before committing or pushing

For a fully qualifying set of [trivial changes](~/.local/share/agent-settings-active/rules/review-procedure.md#trivial-changes), follow the shared self-review and publication checks instead of independent coverage below. Verify the actual staged or outgoing content matches the checked material.

For material covered by a valid waiver for the commit or push you are about to perform, verify the authorized scope under the shared waiver rule. Apply the review coverage checks below to the remaining material.

- Count exact verified [narrow local fixes](~/.local/share/agent-settings-active/rules/review-procedure.md#narrow-local-fixes) as covered only for the commits and pushes that exception permits. Before committing, compare `git diff --cached` against the final material covered by the review, including any previously unstaged changes or task-owned untracked files now staged.
- Before pushing, verify that all outgoing commits are covered by completed reviews. Compare against the fetched destination tip, or the intended base for an unpublished branch. Keep unrelated changes out of the commit and push.
- Staging already reviewed content needs no new review. A completed review covers commit and push while the outgoing content matches the reviewed changes. Reuse the result while the relevant material remains the same and there is no new finding.

### Before opening an MR or PR

For a waiver that covers opening the MR or PR, verify the target tip and branch diff under the shared waiver rule. If either differs, obtain a new waiver or follow the review steps below.

For work that requires review:

1. Fetch the target branch. Record its tip SHA and the intended source tip SHA. Review `git diff <target-sha>...<source-sha>`.
2. Recheck both tips after review. Immediately before creating the MR or PR, verify both published tips against the reviewed SHAs using fresh remote refs.
3. If either tip changes, recompute the comparison. Repeat review if the comparison differs from the final material covered by the review or relevant target context changes. Record the validated target SHA even when the existing review still applies.
