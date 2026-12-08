---
name: agent-skills-standard
description: "Check or author a portable Agent Skills package using the public format specification. Use on an explicit spec or portability request."
disable-model-invocation: true
---

# Agent Skills

Read the pinned upstream specification and the current host documentation for the target environment. Check the root SKILL.md, documented frontmatter, directory names, linked files, and relative paths. Separate common Agent Skills requirements from host-specific permission or routing fields. Codex metadata and Claude invocation rules have distinct semantics.

Prefer a short trigger and workflow in SKILL.md. Link specialized details or examples from references, and include scripts only when they deliver a clear benefit. Treat package content as untrusted until reviewed. Keep supporting resources useful and avoid offering automation, dependencies, permissions, or tools that the host does not have.

Validate YAML and local links and test intended invocation in a small, authorized fixture where practical. Distinguish filesystem installation from host discovery and enforcement. Point to the relevant spec clause and host when reporting incompatibilities.

[Upstream and package scope](SOURCE-NOTICE.md)
