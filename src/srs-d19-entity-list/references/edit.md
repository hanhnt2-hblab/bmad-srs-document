---
name: edit
description: Edit mode — targeted D-19 modifications
---

# Edit Mode — D-19

**Language:** Communicate in `{communication_language}`. Write changes in `{document_output_language}`.

1. Load existing D-19
2. **Check for validation findings** — if `{srs_artifacts}/d19-validation-findings.md` exists, load and address GAPs by severity (CRITICAL → MODERATE → MINOR). Otherwise:
3. Understand user's change request
4. Apply changes — add/modify entities, update サマリ table
5. Impact: new entities → flag D-20 for update. Changed attributes → check D-14 mapping.
6. Update 改訂履歴

## Guardrails
- Do not add entities outside module scope
- Preserve EntityID numbering (append, don't renumber)
- Cross-schema references must use 論理キー
