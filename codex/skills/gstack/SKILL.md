---
name: gstack
description: Use GStack review lenses explicitly. Pick product, engineering, design,
  browser QA or release-readiness review for the requested change.
disable-model-invocation: true
metadata:
  source-repository: https://github.com/garrytan/gstack
  source-commit: 0f66f1996007949edb65e83f31f02fb25ae11de6
---

# GStack

Choose the lens that resolves the user's current decision. Keep the user brief and report findings with evidence.

| Lens | What to deliver |
|---|---|
| Product | User and problem, smallest outcome worth shipping, open product decisions |
| Engineering | Integration boundaries, failure cases, scope and regression checks |
| Design | Evaluate the actual user flow at representative widths and interaction states |
| QA | Reproduce the agreed journey, report actual and expected results with evidence |
| Release readiness | Compare the final diff, targeted tests and remaining rollout dependencies |

If the user wants a review of current work, inspect the worktree and the requested commit range. Keep findings actionable and high-signal. When the project is large enough for independent lenses, assign distinct deliverables to authorized reviewers. Use local previews and existing tooling. Publishing, issue edits, PRs, deployments and paid review panels require the authority already agreed for the task.

See [source and scope](SOURCE-NOTICE.md).
