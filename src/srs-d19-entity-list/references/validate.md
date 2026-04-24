---
name: validate
description: Validate mode — comprehensive GAP analysis for D-19
---

# Validate Mode — D-19 エンティティ一覧

**Goal:** Comprehensive review with 6-type GAP analysis, cross-referencing D-02, D-14, D-20, and source code.

## Process

1. Load D-19 + cross-reference docs (D-02, D-14, D-20, source code if brownfield)
2. Run 5-step analysis
3. Output GAP report

## Step 1: Entity Analysis

- Extract all entities from D-19 サマリ
- Check 種別 classification (共通 = platform-owned → scope guard)
- If D-20 exists: run D-20 との対照 checklist (coverage, physical name match, column match)

## Step 2: Cross-Reference Specs

- **D-02**: Every feature that stores data should have corresponding entity
- **D-04**: Use case data flows should map to entities
- **D-14**: Screen fields should trace to entity attributes
- **Source code** (brownfield): Model classes should have entity coverage

## Step 3: GAP Classification

| GAP Type | Meaning |
| --- | --- |
| **MISSING** | Spec/screen references data object but no entity exists |
| **INCOMPLETE** | Entity exists but missing attributes required by spec/screen |
| **ORPHAN** | Entity exists but no spec/screen references it |
| **UNCLEAR** | FK/relationship ambiguous or inconsistent |
| **CONFLICT** | Two entities seem to store same data, or type contradicts spec |
| **D-20-MISMATCH** | D-19 entity vs D-20 table: name/column/type mismatch |

## Step 4: Report

```markdown
## Review エンティティ一覧 — {Sub-system} — {Date}

### Summary
- Entities: N | GAPs: X (MISSING: a, INCOMPLETE: b, ORPHAN: c, UNCLEAR: d, CONFLICT: e, D-20-MISMATCH: f)

### GAP List
| # | Type | Entity | Description | Source | Recommendation |
| --- | --- | --- | --- | --- | --- |

### Questions for User
1. {Decisions needed before updating D-19}
```

Severity: 🔴 CRITICAL (entity/attribute required by spec but missing), 🟡 MODERATE (missing but non-blocking), 🟢 MINOR (clarification needed).

**Validate-to-Edit handoff:** After presenting report, offer Edit mode. If accepted:
1. Write findings to `{srs_artifacts}/d19-validation-findings.md` with frontmatter
2. Edit mode loads this file and addresses GAPs by severity (CRITICAL → MODERATE → MINOR)
