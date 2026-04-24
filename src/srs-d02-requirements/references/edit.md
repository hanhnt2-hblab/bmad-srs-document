---
name: edit
description: Edit mode — targeted modifications to existing D-02
---

# Edit Mode — D-02 要件定義書

**Goal:** Apply targeted changes to an existing D-02 document while maintaining integrity and updating 改訂履歴.

**Language:** Communicate in `{communication_language}`. Write document changes in `{document_output_language}`.

## Process

1. **Load the existing D-02** from the provided path or expected output location
2. **Check for validation findings** — if `{srs_artifacts}/d02-validation-findings.md` exists and is recent, load it and use as the change request (address findings by severity: Critical → Warning → Info). Otherwise:
3. **Understand the change request** — what specifically needs to change and why
3. **Assess impact:**
   - Does this change affect other sections within D-02?
   - Does this change affect other documents (D-04 use cases, D-14 screens, D-19 entities)?
   - Does this change cross sub-system boundaries?
4. **Apply changes** — modify only the targeted sections, preserve everything else
5. **Update 改訂履歴** — add a new row with date, version bump, change description, author
6. **Update frontmatter** — bump `updated` timestamp
7. **Present a summary** of what changed and any cross-document impact that should be addressed

## Guardrails

- **Scope guard:** Do not add requirements not present in source documents
- **Minimal diff:** Change only what's requested — do not "improve" surrounding text
- **Preserve IDs:** Never renumber existing FR/BR IDs — append new ones
- **Cross-reference:** If changes affect Integration Points, flag for D-15 review
- **Terminology:** Verify any new terms against D-03 glossary
