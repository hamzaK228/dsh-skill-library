---
name: karpathy-guidelines
description: Apply Karpathy-style focused coding on explicit request. Use to expose
  assumptions, bound a diff and define evidence for a coding outcome.
disable-model-invocation: true
metadata:
  source-repository: https://github.com/multica-ai/andrej-karpathy-skills
  source-commit: 2c606141936f1eeef17fa3043a72095b4765b9c2
---

# Karpathy Guidelines

Call out only assumptions that materially affect behavior or scope. Resolve them from repository evidence where possible. If two plausible options lead to different outcomes, name them and the concrete tradeoff.

Start from the requested observable behavior and existing architecture. Keep edits confined to code that serves the goal and remove dead code created by the change. Match local conventions and leave unrelated cleanup for a separate decision. Test a real failure mode when existing checks miss it. Verify the result at the entrypoint the user will use, and report evidence and material limits.

Scale the workflow to the change. A typo needs a focused inspection. A stateful migration deserves a before-and-after check that exercises existing records.

See [source and scope](SOURCE-NOTICE.md).
