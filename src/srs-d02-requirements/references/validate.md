---
name: validate
description: Validate mode — checklist-based review of existing D-02
---

# Validate Mode — D-02 要件定義書

**Goal:** Review an existing D-02 document against quality standards and produce an actionable validation report.

**Language:** Communicate in `{communication_language}`.

## Process

1. **Run deterministic checks first** — offloads mechanical validation:
   ```bash
   python3 scripts/validate-d02.py {path-to-d02} -o {srs_artifacts}/d02-lint.json
   ```
   This checks: section presence, FR/BR ID format/duplicates, vague words in FR, markdown table format, login/logout ADR-007 violations. Read the JSON output — critical/warning findings are already identified.

2. **Load the target D-02** — from the path provided or the expected output location
3. **Load cross-reference documents** if available:
   - D-03 (glossary) — for terminology consistency
   - ADR documents — for architectural compliance
   - D-04, D-14 (if exist) — for traceability check
4. **Run the judgment-based checklist below** — focus on items the script cannot check (testability quality, terminology consistency, traceability, cross-system impact)
5. **Merge script findings + judgment findings** into a unified report by severity

## Validation Checklist

### A. Completeness

| # | Criterion | Severity |
| --- | --- | --- |
| A1 | All 8 sections present (Overview, User Stories, FR, NFR, UI/UX, BR, Integration, Out of Scope)? | Critical |
| A2 | Every FR has a unique ID (FR-SUB-NNN)? | Critical |
| A3 | Every User Story has Acceptance Criteria (Given/When/Then)? | Warning |
| A4 | Out of Scope section explicitly lists exclusions? | Warning |
| A5 | 改訂履歴 present at end of file? | Warning |

### B. Testability

| # | Criterion | Severity |
| --- | --- | --- |
| B1 | Every FR is testable — no vague words ("fast", "easy", "intuitive")? | Critical |
| B2 | Every FR has a clear actor? | Critical |
| B3 | No AND combining multiple requirements in one FR? | Warning |
| B4 | Error states described (not just happy path)? | Warning |

### C. ADR Compliance

| # | Criterion | Severity |
| --- | --- | --- |
| C1 | No login/logout FR for sub-systems (ADR-007)? | Critical |
| C2 | No requirements contradicting accepted ADRs? | Critical |
| C3 | Cross-schema data access via API not direct JOIN (ADR-003)? | Critical |

### D. Terminology & Consistency

| # | Criterion | Severity |
| --- | --- | --- |
| D1 | Terminology consistent with D-03 glossary? | Warning |
| D2 | Actor names consistent throughout? | Warning |
| D3 | Sub-system names use standard codes (MDM, STAFFING, etc.)? | Info |

### E. Traceability

| # | Criterion | Severity |
| --- | --- | --- |
| E1 | Integration Points reference specific sub-systems/APIs? | Warning |
| E2 | Cross-system impact identified? | Warning |
| E3 | FR IDs traceable from User Stories? | Info |

## Report Format

```markdown
## Validation Report — D-02 要件定義書

**Date:** {date}
**Reviewer:** Mary (Analyst)
**File:** {path}

### Summary
- Critical: {N}
- Warning: {N}
- Info: {N}
- Verdict: ✅ Pass / ⚠️ Needs fixes / ❌ Major rework

### Findings

| # | Severity | Section | Issue | Recommendation |
| --- | --- | --- | --- | --- |
| 1 | ❌ Critical | FR | FR-MDM-003 contains AND | Split into FR-MDM-003 and FR-MDM-004 |

### Strengths
- {positive observations}
```

After presenting the report, offer to switch to **Edit mode** to fix findings. If the user accepts, pass findings as a structured edit task:

1. Write the findings table to `{srs_artifacts}/d02-validation-findings.md` with frontmatter:
   ```yaml
   ---
   source: 'srs-d02-requirements:validate'
   target: '{path to D-02}'
   date: '{date}'
   critical_count: N
   warning_count: N
   ---
   ```
2. Instruct Edit mode to load this file and address findings by severity (Critical first)
3. Edit mode marks each finding as resolved in the findings file as it processes them
