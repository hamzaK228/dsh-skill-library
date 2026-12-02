---
name: agent-desktop
description: Explicit invocation only. Reference for using Vercel Agent Desktop to observe native apps, act on accessibility controls, and verify a desktop workflow when the CLI and its permissions are already available.
license: Apache-2.0
---

# Agent Desktop

Use this skill when the user explicitly requests Agent Desktop. Prefer the
desktop or browser tools supplied by the host when the host requires them.
Their interaction and confirmation rules apply.

If the standalone CLI is applicable and already installed, consult
[UPSTREAM.md](UPSTREAM.md) for the status check, platform prerequisites,
accessibility references, and observe–act–verify workflow. Keep its default
headless mode and honor its consent and recovery rules. Take a fresh observation
after a consequential action and before an uncertain retry.

This package carries a workflow reference. Acquiring the runtime, starting its
MCP server, granting OS permissions, opening a debugging port, or exporting
desktop traces requires scope for that action from the current task. Keep any
captures containing private data local to the authorized task.
