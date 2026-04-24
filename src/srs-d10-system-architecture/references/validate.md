---
name: validate
description: Validate mode — checklist review of existing D-10
---

# Validate Mode — D-10 システム構成図

**Goal:** Review an existing D-10 against quality standards and cross-reference D-15.

## Process

1. Load the target D-10
2. Load D-15 (if exists) for IF-ID cross-check
3. Run checklist, output validation report

## Validation Checklist

### A. Structure
| # | Criterion | Severity |
| --- | --- | --- |
| A1 | 対象範囲 has 範囲内 and 範囲外, references D-02? | Critical |
| A2 | All 4 diagram sub-sections present (2.1-2.4)? | Critical |
| A3 | Section 3 has 4 sub-layers (プレゼンテーション/アプリケーション/データ/メッセージング)? | Warning |
| A4 | Section 4 技術・環境 table present? | Warning |
| A5 | 改訂履歴 present? | Warning |

### B. Diagrams
| # | Criterion | Severity |
| --- | --- | --- |
| B1 | 論理構成図: In-Process vs REST correctly distinguished? | Critical |
| B2 | 論理構成図: Style colors applied per layer? | Warning |
| B3 | 論理構成図: Bidirectional uses `<-->`? | Warning |
| B4 | システム連携図: `autonumber` enabled? IF-IDs on arrows? | Critical |
| B5 | Mermaid syntax renders without errors? | Critical |
| B6 | デプロイメント構成図: Reference PNG or common-document? | Warning |

### C. Consistency
| # | Criterion | Severity |
| --- | --- | --- |
| C1 | IF-IDs consistent with D-15 (if exists)? | Critical |
| C2 | 連携システム table uses 4 columns (連携先, 方式, INT/EXT, 役割)? | Warning |
| C3 | Auth/Notification shown as Satellite, not in Monolith Core? | Critical |
| C4 | No contradictions with accepted ADRs? | Critical |

### D. Data Flows
| # | Criterion | Severity |
| --- | --- | --- |
| D1 | Section 5 has flowcharts for main business flows? | Warning |
| D2 | Flowcharts reference IF-IDs? | Warning |

## Report Format

```markdown
## Validation Report — D-10 システム構成図

**Date:** {date}
**Reviewer:** Winston (Architect)

### Summary
- Critical: {N} | Warning: {N} | Info: {N}
- Verdict: ✅ Pass / ⚠️ Needs fixes / ❌ Major rework

### Findings
| # | Severity | Section | Issue | Recommendation |
| --- | --- | --- | --- | --- |
```

**Validate-to-Edit handoff:** After presenting report, offer Edit mode. If accepted:
1. Write findings to `{srs_artifacts}/d10-validation-findings.md` with frontmatter (`source`, `target`, `date`, `critical_count`, `warning_count`)
2. Edit mode loads this file and addresses findings by severity
3. Each resolved finding is marked in the findings file
