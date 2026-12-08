---
name: gsd-planning
description: Plan and resume a complex project with explicit GSD-style milestones.
  Use when phase decisions, progress and verification need durable local records.
disable-model-invocation: true
metadata:
  source-repository: https://github.com/open-gsd/gsd-core
  source-commit: 17043c814ee91685465239c3b47f0f91836cf4ee
---

# GSD Planning

For an authorized milestone, use the project's existing status file, spec or tracker. Keep enough local information to resume: milestone outcome, phase acceptance checks, current progress, decisions, evidence and next action.

1. Discuss the unresolved decisions before planning the phase. Separate accepted requirements from candidate ideas.
2. Split the phase into dependency-ordered work. Keep each slice independently checkable and make any file ownership explicit.
3. Execute the approved phase. Resume from the recorded evidence after a pause. When delegation is authorized and useful, pass only the phase context each worker needs.
4. Verify actual use against the phase's acceptance checks. Fix supported gaps and record unresolved dependencies.
5. Close the phase only once the agreed evidence exists. Treat PRs, tags and external publication as separate actions permitted by the current task.

Use one phase record when sufficient. This local workflow parallels GSD Core's phase cycle and works without a scheduler, phase runner or global hooks.

See [source and scope](SOURCE-NOTICE.md).
