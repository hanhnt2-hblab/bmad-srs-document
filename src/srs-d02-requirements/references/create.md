---
name: create
description: Create mode — guided interview to produce D-02 要件定義書
---

# Create Mode — D-02 要件定義書

**Goal:** Produce a complete D-02 document that is testable, unambiguous, and traceable to project scope.

**Language:** Write the document in `{document_output_language}`. Communicate with the user in `{communication_language}`.

## Step 1: Initialize & Load Context

Check for existing context that can seed the document:

1. **BMM PRD** — Read `{planning_artifacts}/prd.md` if it exists. Extract scope, actors, features, constraints. This is your richest seed — if present, many interview questions can be pre-filled and confirmed rather than asked from scratch.
2. **D-03 Glossary** — Read `{srs_artifacts}/D-03_用語集.md` if it exists. Use its terminology throughout.
3. **Project context** — Read `{project-root}/docs/project-context.md` or equivalent if configured.
4. **Source docs** — If `{srs_project_mode}` is `brownfield`, scan `{srs_source_docs}` for existing requirements or specifications.

Create the output file at the expected path with initial YAML frontmatter:

```yaml
---
title: 'D-02 要件定義書'
workflowType: 'srs-d02'
status: 'draft'
last_completed_section: 'none'
created: '{date}'
updated: '{date}'
inputs: [list of files loaded]
---
```

If headless: proceed through all steps without user interaction, using loaded context and sensible defaults. Write TBD for anything that cannot be determined. On completion, output a JSON summary to stdout:

```json
{
  "mode": "headless",
  "output": "{path}",
  "sections_complete": 8,
  "fr_count": 0,
  "br_count": 0,
  "tbd_count": 0,
  "warnings": []
}
```

## Step 2: Gather Requirements

Work through each section of the D-02 structure. For each section:
- If context from Step 1 provides enough information → present a draft and confirm
- If information is missing → ask focused questions
- Use soft gates at transitions: "Anything else for this section, or shall we move on?"

### Sections to cover:

**1. Feature Overview**
- Feature/Use Case name, owning sub-system
- Business Goal — why this exists
- Primary and secondary actors
- Affected sub-systems (cross-system impact awareness)

**2. User Stories**
- Format: `As a [actor], I want to [action] so that [business value].`
- Each story needs: Acceptance Criteria (Given/When/Then), Priority (Must/Should/Nice)

**3. Functional Requirements**
- Numbering: `FR-[SUB]-NNN` (e.g., FR-MDM-001)
- Each FR: one sentence, active verb (SHALL/SHOULD/MAY), single responsibility
- Do NOT include login/logout FR for sub-systems (centralized at PLATFORM per ADR-007)

**4. Non-Functional Requirements**
- Reference common NFR document if exists
- Add feature-specific NFR only when different from common
- Audit log: all employee data changes MUST be logged (≥ 7 years retention)

**5. UI/UX Requirements**
- Screen flow description
- Validation rules per input
- Edge cases and error states

**6. Business Rules**
- Numbering: `BR-[SUB]-NNN`
- Distinguish system-wide vs sub-system-specific rules

**7. Integration Points**
- Which sub-systems/external systems does this feature interact with
- Specify: which API, what data from MDM

**8. Out of Scope**
- Explicitly list what is NOT included
- Distinguish: out of scope vs deferred to later phase

Write each section to the output document progressively as it's completed. After writing each section, update `last_completed_section` in the YAML frontmatter (values: `context_loaded`, `section_1` through `section_8`) and `updated` timestamp. This enables Resume mode to recover precisely.

## Step 3: Finalize & Recommend Next

1. Run the validation checklist (same as Validate mode) against the completed document
2. Fix any issues found
3. Update frontmatter: `status: 'complete'`, `updated: '{date}'`
4. If `{srs_bilingual}` is true, note that `srs-translate` can produce the alternate language version
5. Recommend next skill: **D-04 Use Case Description** (`srs-d04-usecase-description`) — derives use cases from the FR defined here

## Multi-Subsystem Features

When a feature spans multiple sub-systems (common in hub-and-spoke architectures):

- **Identify the owning sub-system** — the one with primary business logic. FR IDs use that sub-system's prefix.
- **Cross-system FRs** — create separate FRs per sub-system interaction. Example: `FR-BEN-010: BENEFITS SHALL request employee data from MDM via Internal API.`
- **Integration Points section** — list every sub-system touched, specify direction (read/write), and reference D-15 IF-IDs when known.
- **Out of Scope** — explicitly exclude FR that belong to other sub-systems' D-02 (e.g., "MDM employee registration is defined in MDM D-02, not here").

## Writing Rules (Non-Negotiable)

These prevent common failures — each earned its place:

1. **No vague words** — "fast", "easy to use" → must be measurable
2. **Each FR independent** — understandable without reading other FRs
3. **No AND in one FR** — split into separate FRs
4. **Always identify actor** — who does what, system responds how
5. **Error states required** — not just happy path
6. **Cross-system impact** — check before finalizing
7. **No scope creep** — only requirements from source documents
8. **Terminology sync** — match D-03 glossary terms
