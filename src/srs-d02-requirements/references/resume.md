---
name: resume
description: Resume mode — recover interrupted D-02 creation session
---

# Resume Mode — D-02 要件定義書

**Goal:** Recover an interrupted Create session and continue from the exact point of interruption.

## Process

1. **Read the existing output file** at `{planning_artifacts}/D-02_要件定義書.md`
2. **Check YAML frontmatter** for `last_completed_section` and `status`
3. **Determine re-entry point:**

| `last_completed_section` | Action |
| --- | --- |
| `none` or missing | Restart from Step 1 (init) |
| `context_loaded` | Resume at Step 2 (gather) — section 1 |
| `section_1` through `section_7` | Resume at Step 2 (gather) — next section |
| `section_8` | Resume at Step 3 (finalize) |
| `complete` | Offer Validate or Edit instead |

4. **Re-read input files** listed in frontmatter `inputs` array to restore context
5. **Continue Create mode** from the identified section — load `references/create.md` and skip to the appropriate section in Step 2
6. **Preserve existing content** — append to the document, do not overwrite completed sections
