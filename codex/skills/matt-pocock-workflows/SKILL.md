---
name: matt-pocock-workflows
description: Route Matt Pocock engineering workflows. Invoke explicitly to choose
  a local skill, audit library docs, or scaffold course exercises.
disable-model-invocation: true
metadata:
  source-repository: https://github.com/mattpocock/skills
  source-commit: b2fb44151ea2afdfc7a15b5928eff495285e2dc4
---

# Matt Pocock Workflows

Use one specialist that matches the requested deliverable. Refer to the current catalog for exact names. Apply local invocation policy before opening or invoking an existing workflow.

| Request | Existing specialist |
|---|---|
| Resolve assumptions and edge cases in a brief | `grilling`, or `grill-with-docs` by explicit invocation |
| Reproduce a failure and test a hypothesis | `diagnosing-bugs` |
| Build behavior from tests | `tdd` |
| Find stable boundaries in a codebase | `codebase-design` |
| Define domain terms and invariants | `domain-modeling` |
| Review changes against a brief and repo conventions | `code-review`, with current staged, unstaged and untracked scope checked separately when requested |

For a library documentation audit, inspect source exports and how readers use the package. Check each supported mode has a working quick start, each core concept has a teaching location, and each public export has a reference entry. Check examples against the source version and report broken links and undocumented exports with evidence. Follow the project's existing documentation structure and validation commands.

For a lesson or course exercise, use the project's conventions found in nearby exercises. Derive section and exercise names from the approved course plan. Separate learner prompts and starter files from solutions and explainers where the course uses that split. Check intended starter/solution behavior with the course's own lint and test commands.

For a software-factory brief, capture inputs, triggers, task ownership, execution environment, evidence and stop conditions. Keep proposals about architecture separate from authorizing any automation.

Treat Git hooks and Shoehorn migrations as project-specific setup. Review current hook ownership or installed dependencies and produce a scoped proposal when requested. Preserve the project's safeguards and test style.

See [source and scope](SOURCE-NOTICE.md).
