---
name: validate
description: Validate mode — 2-phase review (content + format) with cross-D-20 duplicate check
---

# Validate Mode — D-20 テーブル定義書

**Goal:** Comprehensive review including D-19↔D-20 match, cross-D-20 duplicate detection, and format compliance.

## Phase 1: Content & Consistency

### A. Structure
| # | Criterion | Severity |
| --- | --- | --- |
| A1 | Schema matches `schema_<module>` mapping? | Critical |
| A2 | §2 ↔ §3: all tables present, ID=N matches 3.N? | Critical |
| A3 | 標準列 convention defined and consistent? | Critical |
| A4 | 改訂履歴 present? | Warning |

### B. PK & Standard Columns
| # | Criterion | Severity |
| --- | --- | --- |
| B1 | PK follows project convention (IDENTITY)? | Critical |
| B2 | Audit + 論理削除 present (or exception documented)? | Critical |

### C. Naming
| # | Criterion | Severity |
| --- | --- | --- |
| C1 | Prefix `m_`/`t_` correct? | Critical |
| C2 | snake_case consistent? | Warning |
| C3 | Index naming `idx_{table}_{col}`? | Warning |

### D. Types
| # | Criterion | Severity |
| --- | --- | --- |
| D1 | No PostgreSQL ENUM? | Critical |
| D2 | NUMERIC for money? | Critical |
| D3 | TIMESTAMP WITH TIME ZONE for audit? | Warning |

### E. FK & 論理キー
| # | Criterion | Severity |
| --- | --- | --- |
| E1 | Same-schema FK: 備考 `参照: …`? | Critical |
| E2 | Cross-schema: 論理キー, no REFERENCES? | Critical |

### F. Index
| # | Criterion | Severity |
| --- | --- | --- |
| F1 | UNIQUE for business keys? | Critical |
| F2 | FK columns indexed for large tables? | Warning |
| F3 | Every index has 目的 column? | Warning |
| F4 | No redundant indexes (prefix overlap)? | Info |

### G. D-19↔D-20 Match
| # | Criterion | Severity |
| --- | --- | --- |
| G1 | Every D-19 entity (マスタ/データ) has table in D-20? | Critical |
| G2 | Physical names consistent? | Critical |
| G3 | Column coverage matches D-19 attributes? | Warning |

### H. Cross-D-20 Duplicate Check
Scan other D-20 files in workspace. Flag if same 物理テーブル名 is fully defined (§2+§3) in two different D-20s — Warning severity. References in 備考 are OK.

## Phase 2: Format & Metadata

- Language rule: JP filename → JP content only
- 改訂履歴: 4 columns, date format YYYY-MM-DD
- Markdown table: `| --- |` separators, no padding

## Report

Standard format with severity. After presenting, offer Edit mode.
