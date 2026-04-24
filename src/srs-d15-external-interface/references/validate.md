---
name: validate
description: Validate mode — review existing D-15
---

# Validate Mode — D-15

## Checklist

### A. Structure
| # | Criterion | Severity |
| --- | --- | --- |
| A1 | I/F一覧 has 7 columns? | Critical |
| A2 | 備考 after I/F一覧 explaining INT/EXT? | Warning |
| A3 | Every IF has 詳細仕様 section? | Critical |
| A4 | エラー処理 covers ALL IFs? | Critical |
| A5 | 改訂履歴 present? | Warning |

### B. Classification
| # | Criterion | Severity |
| --- | --- | --- |
| B1 | INT vs EXT correctly assigned? | Critical |
| B2 | Auth/Notification classified as EXT? | Critical |
| B3 | Uses 連携モジュール (INT) vs 連携システム (EXT) correctly? | Warning |

### C. Consistency
| # | Criterion | Severity |
| --- | --- | --- |
| C1 | IF-IDs match D-10 section 3.2? | Critical |
| C2 | Bidirectional IFs have 方向 field? | Warning |
| C3 | トレーサビリティ column references D-02 FR? | Warning |

**Validate-to-Edit handoff:** After presenting report, offer Edit mode. If accepted:
1. Write findings to `{srs_artifacts}/d15-validation-findings.md` with frontmatter
2. Edit mode loads this file and addresses findings by severity
