---
name: edit
description: Edit mode — targeted D-20 modifications
---

# Edit Mode — D-20

1. Load existing D-20 + check for validation findings
2. If findings exist: address by severity
3. Otherwise: understand change (add table, modify columns, add index)
4. Apply changes:
   - New table → add to §2 (next ID) + add §3.N section
   - Modified columns → update §3.N, verify FK/論理キー
   - New index → add with 目的 justification
5. Impact: schema changes → flag D-19 for sync. Column changes → check D-14 mapping.
6. Update 改訂履歴

## Guardrails
- Never renumber existing table IDs in §2
- Cross-schema FK → only 論理キー
- Every new index must have 目的
- Scope: only this module's schema
