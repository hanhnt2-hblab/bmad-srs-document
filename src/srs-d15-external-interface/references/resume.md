---
name: resume
description: Resume mode — recover interrupted D-15 creation
---

# Resume Mode — D-15 外部・連携IF設計書

**Goal:** Recover interrupted Create session precisely.

**Language:** Communicate in `{communication_language}`.

## Process

1. **Read output file**, check `last_completed_section` in frontmatter
2. **Re-read input files** from `inputs` array (especially D-10 for IF-IDs)
3. **Determine re-entry point:**

| `last_completed_section` | Action |
| --- | --- |
| `none` / missing | Restart from Step 1 |
| `context_loaded` | Resume at section 1 概要 |
| `section_1` | Resume at section 2 I/F一覧 |
| `section_2` | Resume at section 3 I/F詳細仕様 (continue from last IF written) |
| `section_3` | Resume at section 4 連携フロー |
| `section_4` | Resume at section 5 エラー処理 |
| `section_5` | Resume at Step 3 (finalize) |

4. **Preserve existing content** — especially I/F一覧 table entries and completed 詳細仕様
5. For section 3 (詳細仕様): check which IF-IDs already have detail written, continue from next unwritten IF

## Recovery Guardrails

- If frontmatter corrupted: scan for last IF-ID written in section 3 to infer progress
- Verify IF-IDs still match D-10 (may have changed since interruption)
