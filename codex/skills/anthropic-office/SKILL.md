---
name: anthropic-office
description: "Select a native Office or PDF workflow for DOCX, XLSX, PPTX and PDF when the user requests the Anthropic skills pack."
disable-model-invocation: true
---

# Anthropic Office

Use the file type and requested result to choose a single native document tool or installed compatible skill. In Claude, the corresponding official skill names are `docx`, `xlsx`, `pptx`, and `pdf`. In Codex look for Documents, Spreadsheets, Presentations, or PDF runtime capability. Check availability before editing, and use tools that preserve the requested features.

- **DOCX:** Preserve styles, sections, tables, comments and tracked changes when requested. Retain an unmodified source and visually review the result.
- **XLSX:** Preserve types, formulas, date semantics, validation, and workbook structure. Distinguish formulas present in the file from recalculated results and inspect errors.
- **PPTX:** Preserve slide masters, layouts, notes, and editable objects. Render before delivery, and check cropped labels and inconsistent text fit.
- **PDF:** Separate extraction, OCR, editing, and export. Check page count and order, scan text quality, and any signature, form, or annotation needs.

Keep previews and temporary conversions local. Document any unsupported feature or missing runtime. This entrypoint uses existing host tools and points to the four official workflows in its source notice.

[Source notice](SOURCE-NOTICE.md)
