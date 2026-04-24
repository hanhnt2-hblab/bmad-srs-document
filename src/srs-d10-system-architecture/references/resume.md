---
name: resume
description: Resume mode — recover interrupted D-10 creation
---

# Resume Mode — D-10 システム構成図

**Goal:** Recover interrupted Create session and continue from the exact point of interruption.

**Language:** Communicate in `{communication_language}`.

## Process

1. **Read the existing output file** at `{planning_artifacts}/D-10_システム構成図.md`
2. **Check YAML frontmatter** for `last_completed_section` and `status`
3. **Re-read input files** listed in frontmatter `inputs` array to restore context
4. **Determine re-entry point:**

| `last_completed_section` | Action |
| --- | --- |
| `none` / missing | Restart from Step 1 (init) — load context files |
| `context_loaded` | Resume at Step 2 — section 1 概要 |
| `section_1` | Resume at Step 2 — section 2.1 論理構成図 |
| `section_2` | Resume at Step 2 — section 3 構成要素 |
| `section_3` | Resume at Step 2 — section 4 技術・環境 |
| `section_4` | Resume at Step 2 — section 5 データフロー |
| `section_5` | Resume at Step 3 (finalize) |
| `complete` | Document already complete — offer **[V] Validate** or **[E] Edit** instead |

5. **Continue Create mode** from the identified section — load `references/create.md` and skip to the appropriate point in Step 2
6. **Preserve existing content** — do not overwrite completed sections or diagrams

## Recovery Guardrails

- If frontmatter is corrupted or missing: scan document content to infer last completed section (look for section headers)
- If input files have changed since session start: note discrepancies but continue (flag in warnings)
- Update `last_completed_section` after each section to maintain progress tracking
