---
name: superpowers
description: Apply the Superpowers delivery workflow to an explicitly selected build.
  Use for an approved design, implementation plan and evidence-based verification.
disable-model-invocation: true
metadata:
  source-repository: https://github.com/obra/superpowers
  source-commit: 22f0b463e7a5e579904dd6211a520321035526f7
---

# Superpowers

For the current task, choose the steps you need:

1. Agree on the user-visible behavior, scope and how to prove completion. Record material tradeoffs for larger changes.
2. Plan testable slices, identifying the files or components involved and the check that will show each slice works. Respect existing project architecture and authorize worktrees only as needed.
3. Implement the slices in the agreed workspace. Where a behavior test is needed, observe its failure for the intended reason, make the smallest complete change, and observe the test pass. Use existing verification when it already covers the behavior.
4. Review the resulting diff against the approved scope. Inspect staged, unstaged and relevant untracked files for work-in-progress review. For substantial work, use separately scoped reviewers when authorized.
5. Before saying a check passed, read fresh output and exit status for the final change. Carry forward any incomplete or unavailable verification.

Native Superpowers uses its own startup integration and skills dispatch. Treat this entrypoint as a self-contained local workflow. A cached native plugin may already provide equivalent commands in Claude Code. Pick one implementation for the task and retain the user's workflow and permissions.

See [source and scope](SOURCE-NOTICE.md).
