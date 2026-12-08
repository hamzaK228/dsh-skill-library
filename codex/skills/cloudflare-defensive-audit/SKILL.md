---
name: cloudflare-defensive-audit
description: Review user-owned code for defensive security issues and produce a coverage
  ledger, evidence-based findings, and fixes.
disable-model-invocation: true
---

# Defensive code review

Confirm the code snapshot, ownership, scope and reporting destination. Review source and configuration for security boundaries, including authentication and authorization, tenant and data isolation, secret handling, dependency hygiene, request validation, and safe defaults. Adapt the coverage list to the actual stack.

Build a coverage ledger with component, boundary, reviewed files and state (reviewed, partial, unavailable or out of scope). For each supported finding, identify the affected role or permission, expected control, evidence in code, impact, confidence and a concrete remediation. Ask a permitted reviewer to verify the evidence independently from the same snapshot when that adds value. Merge duplicates and record uncertainty. Prefer source-to-control reasoning and verification of safe behavior such as ordinary unauthorized requests being rejected by existing tests. Give a short Markdown report and structured JSON only when requested.

Use read-only analysis and defensive checks of the authorized code. Exclude exploit construction, vulnerability reproduction, actions against live targets, offensive automation, and disclosure or uploads. If a finding cannot be established without those activities, report it as unverified and describe a defensive code correction or regression invariant.

[Source and scope](SOURCE-NOTICE.md).
