---
name: ecc-workflow
description: Apply ECC-style working-set and handoff practices on explicit request.
  Use when coordinating development, review and session continuity across assistants.
disable-model-invocation: true
metadata:
  source-repository: https://github.com/affaan-m/ECC
  source-commit: 4adeee6732a12d1540f49a4d50a38ce8c97f9a53
---

# ECC Workflow

Select the smallest useful set of rules, skills and reviewer roles for this task. Respect project-specific instructions and handoffs. Use existing TDD, debugging, review or writing skills whose actual trigger matches. Quote constraints in brief handoffs rather than copying a whole catalog.

- At kickoff, capture task outcome, available evidence, constraints and the next runnable check.
- During execution, record meaningful decisions and verified results where the scoped project already stores them.
- Before handoff, include changed files, checks and observed results, open questions and the next action. Keep private data and credentials out of the handoff.
- To improve a recurring workflow, compare the previous action and failure first. Suggest a small project-local change only when it removes demonstrated friction.

Review agent settings and hooks only when asked, using bounded local inspection. Treat memory persistence, global defaults, provider connections, outside communication and execution of tooling as separately authorized actions. This workflow uses the current assistants' existing tools and state.

See [source and scope](SOURCE-NOTICE.md).
