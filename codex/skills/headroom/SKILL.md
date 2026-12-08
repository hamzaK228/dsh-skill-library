---
name: headroom
description: "Evaluate context compression with synthetic fixtures or a project-approved Headroom runtime. Use when explicitly asked for Headroom."
disable-model-invocation: true
---

# Headroom

Pick one representative input shape such as repeated JSON rows, long logs, or search results. Record the baseline byte count, the tokenizer and model if measuring tokens, and a few facts an answer must preserve. Use synthetic data by default.

For an authorized local Headroom runtime, discover the installed version and invocation from its manifest or help. Prefer a standalone compression call on a disposable fixture. Compare the result to the original and verify critical identifiers, errors, causal steps and boundaries. If output references discarded context, check that retrieval can recover the correct original within that test's scope. Report test conditions, observed savings and any quality loss. Retain the original for evidence.

Without the runtime, use targeted reads or present an evaluation plan and mark measurement pending. Wrapping an agent, changing proxy/provider routing, starting a worker, enabling persistent caches and downloading optional models are distinct actions. Keep real prompts and tokens out of fixtures and reports.

[Upstream and package scope](SOURCE-NOTICE.md)
