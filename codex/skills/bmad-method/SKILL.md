---
name: bmad-method
description: Plan and deliver a BMad-style software change by explicit invocation.
  Scale discovery, UX, architecture and story verification to the change.
disable-model-invocation: true
metadata:
  source-repository: https://github.com/bmad-code-org/BMAD-METHOD
  source-commit: 5b9138e610fb5f9d16e302b4be3f5f031f440864
---

# BMad Method

Choose the depth before creating artifacts.

- **Fast lane.** For a small feature with established patterns, record the expected behavior, changed surface and acceptance checks. Build and verify in one slice.
- **Full depth.** For a new product area or multiple system boundaries, capture a brief, resolve the decisions that affect architecture and UX, then split delivery into independently verifiable stories.

For a story, state its user goal, required behavior, scope boundaries, dependencies and observable acceptance criteria. Reuse the project's existing spec and QA documents. Keep product, UX, implementation and verification responsibilities explicit, with handoffs only when they help. Preserve decisions made during discovery so later work can resume without repeating it.

Use installed tools appropriate to the approved slice. Native BMad modules and orchestration are separate from this workflow. Treat external tickets, deployments, paid services and unattended runs as actions governed by the current scope.

See [source and scope](SOURCE-NOTICE.md).
