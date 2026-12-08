---
name: prompt-master
description: "Draft a paste-ready prompt for a named AI tool when explicitly invoked. Preserve task scope and target-specific requirements."
disable-model-invocation: true
---

# Prompt Master

Identify the target tool and model when they change the supported format. Use official current docs for uncertain syntax, flags or constraints. Collect the target outcome, authorized input, deliverable and verification criteria. Ask only about choices that affect the result.

- For coding agents, spell out the allowed project or files, required behavior, permitted side effects, verification steps, and where to stop if blocked. Include the user's original facts and constraints without inserting secret values or private material they did not ask to share.
- For visual tools, specify the subject, composition, material, lighting, camera or timing, and required text. Add tool-specific parameters only when verified for that version.
- For research or writing tools, specify sources or input, audience, format, and how to report uncertainty.

Return one prompt ready to review and paste. Name consequential assumptions briefly. Executing the prompt, sending it to another service, generating media, or spending credits is a separate task requiring the relevant authorization.

[Upstream and package scope](SOURCE-NOTICE.md)
