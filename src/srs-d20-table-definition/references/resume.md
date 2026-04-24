---
name: resume
description: Resume mode — recover interrupted D-20 creation
---

# Resume Mode — D-20 テーブル定義書

**Goal:** Recover interrupted Create session precisely.

**Language:** Communicate in `{communication_language}`.

## Process

1. **Read output file**, check `last_completed_section` in frontmatter
2. **Re-read D-19** from `inputs` array for entity-to-table mapping
3. **Determine re-entry point:**

| `last_completed_section` | Action |
| --- | --- |
| `none` / missing | Restart from Step 1 |
| `context_loaded` | Resume at §1 はじめに |
| `section_1` | Resume at §2 テーブル一覧 |
| `section_2` | Resume at §3 — first table detail |
| `table_N` (e.g. `table_5`) | Resume at table N+1 in §3 |
| `all_tables` | Resume at Step 3 (finalize) |

4. **Preserve existing content** — especially §2 テーブル一覧 and completed §3.N tables
5. For §3 tables: check which §3.N subsections exist, continue from next unwritten table

## Recovery Guardrails

- If frontmatter corrupted: count §3.N subsections to determine last table written
- §2 IDs must stay consistent with §3.N — never renumber during resume
- 標準列 block should already exist from initial creation — verify presence
