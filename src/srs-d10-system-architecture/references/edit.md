---
name: edit
description: Edit mode — targeted modifications to existing D-10
---

# Edit Mode — D-10 システム構成図

**Goal:** Apply targeted changes while maintaining IF-ID consistency and diagram integrity.

**Language:** Communicate in `{communication_language}`. Write changes in `{document_output_language}`.

## Process

1. Load existing D-10
2. **Check for validation findings** — if `{srs_artifacts}/d10-validation-findings.md` exists and is recent, load and use as structured change request (address by severity: Critical → Warning → Info). Otherwise:
3. Understand change request from user
4. Assess impact — does this affect D-15 IF-IDs? D-20 schema references?
5. Apply changes — modify only targeted sections
6. Re-validate Mermaid syntax of any modified diagrams
7. Update 改訂履歴

## Guardrails

- **IF-ID consistency:** If adding/removing interfaces, flag D-15 for update
- **Diagram integrity:** After editing any Mermaid diagram, verify syntax renders
- **ADR compliance:** Verify changes don't violate accepted ADRs
- **Minimal diff:** Change only what's requested
