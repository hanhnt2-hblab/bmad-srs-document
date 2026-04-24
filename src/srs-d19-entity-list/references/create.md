---
name: create
description: Create mode — produce D-19 エンティティ一覧
---

# Create Mode — D-19 エンティティ一覧

**Goal:** Produce entity list with サマリ, detailed definitions, and D-20 mapping readiness.

**Language:** Document in `{document_output_language}`. Communicate in `{communication_language}`.

## Step 1: Initialize & Load Context

1. **D-10 Architecture** — Extract sub-system scope, data layer, schema mapping.
2. **D-02 Requirements** — Extract data entities implied by FR.
3. **Brownfield** — Read `data-models.md` from `bmad-document-project` output. This is the richest seed for brownfield — model classes, fields, relationships already extracted.
4. **Database schema rules** — Load knowledge about `schema_<module>` mapping, naming conventions.

Create output with frontmatter including `last_completed_section`.

**Scope confirmation gate:** Before proceeding to Step 2, confirm with user: target sub-system, schema name (`schema_<module>`), and which D-02 features are in scope. In headless mode, infer from D-10 and D-02.

## Step 2: Gather & Generate

**§1 はじめに / サマリ** — Purpose, target schema, scope. Entity summary table:

| EntityID | エンティティ名 | 種別 | ドメイン | 概要 |
| --- | --- | --- | --- | --- |

種別 values: `マスタ` (master data), `データ` (transaction), `共通` (platform-owned — NOT defined in this D-19).

**§2-N Entity Details** — Per entity:
- EntityID (E-XXX), name, domain classification
- Attributes table: 属性名, 物理名, 型, PK, FK, NOT NULL, 備考
- FK references: intra-schema → direct FK ref. Cross-schema → 論理キー (no DB FK, note target schema).
- Relationships to other entities

**D-20 との対照** (optional but recommended) — Mapping table: EntityID ↔ テーブル物理名 ↔ 他サブシステムのD-20収載先.

Update `last_completed_section` progressively.

## Step 3: Finalize

1. Verify entity coverage vs D-02 scope
2. Verify 種別 classification (共通 entities should NOT be defined here)
3. Verify FK/論理キー distinction
4. Update frontmatter: `status: 'complete'`, `updated: '{date}'`
5. Recommend next: **D-20 Table Definition** (`srs-d20-table-definition`)

**Headless mode:** If `--headless`, proceed without interaction. Infer from D-10 + D-02 + data-models.md. Output JSON:
```json
{"mode": "headless", "output": "{path}", "entity_count": 0, "master_count": 0, "data_count": 0, "tbd_count": 0, "warnings": []}
```

## Rules (Non-Negotiable)

1. **Entity classification** — マスタ/データ/共通 must be accurate. 共通 entities belong to platform, not this D-19.
2. **FK boundary** — Same schema: real FK. Cross schema: 論理キー with `DB FK なし` in 備考.
3. **No cross-schema JOIN** — ADR-003 compliance.
4. **Naming** — prefix `m_` master, `t_` transaction for physical names.
5. **Scope** — Only entities belonging to this module's schema.
