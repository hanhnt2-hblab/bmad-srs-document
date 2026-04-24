---
name: resume
description: Resume mode — recover interrupted D-19 creation
---

# Resume Mode — D-19 エンティティ一覧

**Goal:** Recover interrupted Create session precisely.

**Language:** Communicate in `{communication_language}`.

## Process

1. **Read output file**, check `last_completed_section` in frontmatter
2. **Re-read input files** from `inputs` array
3. **Determine re-entry point:**

| `last_completed_section` | Action |
| --- | --- |
| `none` / missing | Restart from Step 1 |
| `context_loaded` | Resume at scope confirmation gate |
| `summary` | Resume at Step 2 — first entity detail |
| `entity_N` (e.g. `entity_5`) | Resume at entity N+1 in detail section |
| `d20_mapping` | Resume at Step 3 (finalize) |

4. **Preserve existing content** — especially サマリ table and completed entity details
5. For entity details: check which EntityIDs already have detail written, continue from next

## Recovery Guardrails

- If frontmatter corrupted: count §2 entries vs §3 subsections to infer progress
- Partially written entities: complete the partial entity before moving to next
