---
name: create
description: Create mode — produce D-20 テーブル定義書
---

# Create Mode — D-20 テーブル定義書

**Goal:** Produce physical schema documentation sufficient for DDL/Flyway migration writing.

**Language:** Document in `{document_output_language}`. Communicate in `{communication_language}`.

## Step 1: Initialize & Load Context

1. **D-19 Entity List** — Primary input. Every entity maps to one or more tables.
2. **Brownfield** — Read `data-models.md` for existing model definitions.
3. **Database schema rules** — `schema_<module>` mapping, naming conventions, ADR-003.
4. **Existing D-20s** — Scan for other D-20 files to avoid duplicate table definitions.

Create output with frontmatter including `last_completed_section`.

## Step 2: Gather & Generate

**§1 はじめに** — Purpose, DB engine (Aurora PostgreSQL), schema name (`schema_<module>`), table prefix conventions (`m_`/`t_`), PK strategy (BIGINT + GENERATED ALWAYS AS IDENTITY), 区分 rule (VARCHAR, no PG ENUM).

**標準列 block** — Define once at start of §3:

| 論理名 | 物理名 | 型 | NOT NULL | デフォルト | 備考 |
| --- | --- | --- | --- | --- | --- |
| 作成日時 | created_at | TIMESTAMP WITH TIME ZONE | ✓ | CURRENT_TIMESTAMP | - |
| 更新日時 | updated_at | TIMESTAMP WITH TIME ZONE | ✓ | CURRENT_TIMESTAMP | - |
| 作成者 | created_by | VARCHAR(100) | ✓ | - | ユーザー ID |
| 更新者 | updated_by | VARCHAR(100) | ✓ | - | ユーザー ID |
| 削除フラグ | is_deleted | CHAR(1) | ✓ | '0' | 0=有効 1=論理削除 |

**§2 テーブル一覧** — ID column synced with §3 subsection numbering:

| ID | 論理名 | 物理名 | エンティティ | 概要 |
| --- | --- | --- | --- | --- |

**§3 テーブル定義詳細** — Per table (§3.N matching ID in §2):
- Status (fixed/draft), 物理名 (`schema_<module>.table_name`), 概要, 備考 (＋標準列)
- Column table: No., 論理名, 物理名, 型, NOT NULL, PK, FK, デフォルト値, 備考
- Cross-schema refs: 備考 = `論理キー（schema_xxx.table.column、DB FK なし）`
- **Index table** with mandatory 目的 column:

| インデックス名 | 対象カラム | UNIQUE | 目的（なぜこの index か） |
| --- | --- | --- | --- |

**改訂履歴** at end.

Update `last_completed_section` per table group.

## Step 3: Finalize

1. Verify §2 IDs match §3.N numbering
2. Verify all D-19 entities have corresponding tables
3. Verify no cross-schema FK (only 論理キー)
4. Verify every index has 目的
5. Update frontmatter: `status: 'complete'`, `updated: '{date}'`
6. Recommend next: **D-32 Effort Estimation** or **D-26 Test Policy**

**Headless mode:** If `--headless`, proceed without interaction. Derive tables from D-19 entities + data-models.md. Output JSON:
```json
{"mode": "headless", "output": "{path}", "table_count": 0, "index_count": 0, "tbd_count": 0, "warnings": []}
```

## Rules (Non-Negotiable)

1. **`schema_<module>`** must match project schema mapping
2. **No FK across schemas** (ADR-003) — use 論理キー
3. **No PostgreSQL ENUM** for 区分 — use VARCHAR
4. **Every index needs 目的** — why this index exists, what query it serves
5. **Prefix** `m_` master, `t_` transaction
6. **§2 ID = §3.N** — consistent numbering
7. **PK** = BIGINT + GENERATED ALWAYS AS IDENTITY (per project convention)
8. **Scope** — only tables in this module's schema. Do not define tables from other schemas.

## PostgreSQL Type Reference

| Need | Type | Note |
| --- | --- | --- |
| PK surrogate | BIGINT + IDENTITY | GENERATED ALWAYS AS IDENTITY |
| FK internal | BIGINT | |
| Code/区分 | VARCHAR(n) | No PG ENUM |
| Date | DATE | |
| Audit time | TIMESTAMP WITH TIME ZONE | |
| Money | NUMERIC(p, s) | Specify p, s |
| Boolean | BOOLEAN | |
| Long text | TEXT | |
| Path/key | VARCHAR(500) | |
