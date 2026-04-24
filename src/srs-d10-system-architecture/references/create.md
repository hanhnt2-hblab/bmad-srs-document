---
name: create
description: Create mode — produce D-10 システム構成図
---

# Create Mode — D-10 システム構成図

**Goal:** Produce a complete D-10 document with 4 Mermaid diagrams, architecture components, technology stack, and data flows.

**Language:** Document in `{document_output_language}`. Communicate in `{communication_language}`.

## Step 1: Initialize & Load Context

Check for existing context:
1. **D-02 Requirements** — Read `{planning_artifacts}/D-02_要件定義書.md` if exists. Extract scope, sub-systems, integration points.
2. **BMM Architecture** — Read `{planning_artifacts}/architecture.md` if exists (BMM artifact).
3. **Project context** — ADR documents, common-document platform guides.
4. **Brownfield** — If `{srs_project_mode}` is `brownfield`, scan `{srs_source_docs}` for existing architecture docs.

Create output file with frontmatter:
```yaml
---
title: 'D-10 システム構成図'
workflowType: 'srs-d10'
status: 'draft'
last_completed_section: 'none'
created: '{date}'
updated: '{date}'
inputs: []
---
```

## Step 2: Gather & Generate

For each section, gather info from user (or infer from context in headless mode), then generate:

**1. 概要** — 目的 (bullet list), 対象範囲 (in/out scope referencing D-02)

**2. アーキテクチャ図** — 4 mandatory sub-sections:

- **2.1 論理構成図** (`graph TB`) — Layer subgraphs: ユーザー層, プレゼンテーション層, Modular Monolith Core, Satellite Microservices, データ層. Rules: `<-->` bidirectional, `-->` one-way, In-Process Call within monolith, REST for satellites. Style colors: FE `#e1f5ff`, target module `#fff4e1`, linked modules `#fce4ec`, satellites `#f3e5f5`, data `#e8f5e9`.

- **2.2 システム連携図** (`sequenceDiagram` with `autonumber`) — Main integration flows. Each arrow carries IF-ID (INT-XXX/EXT-XXX). Must be consistent with D-15.

- **2.3 機能モジュール構成図** (`graph LR`) — Internal modules of the target sub-system and their relationships.

- **2.4 デプロイメント構成図** — Reference PNG if exists, otherwise text description. Bullet points for sub-system-specific infrastructure.

**3. システム構成要素** — 4 layers: プレゼンテーション層, アプリケーション層, データ層, メッセージング層. Plus 外部・連携システム table (4 columns: 連携先, 方式, INT/EXT, 役割・内容).

**4. 技術・環境** — Technology stack table.

**5. 主なデータフロー** — Per business flow: `flowchart LR` with IF-IDs.

**改訂履歴** — at end of file.

Update `last_completed_section` after each section is written.

## Step 3: Finalize

1. Verify all Mermaid syntax is valid
2. Verify IF-IDs are consistent across sections
3. Run validation checklist
4. Update frontmatter: `status: 'complete'`, `updated: '{date}'`
5. Recommend next: **D-15 External Interface** (`srs-d15-external-interface`)

**Headless mode:** If `--headless`, proceed through all steps without user interaction. Use loaded context to infer architecture. Write TBD for anything undetermined. On completion, output JSON:
```json
{"mode": "headless", "output": "{path}", "diagrams_generated": 4, "if_ids": [], "tbd_count": 0, "warnings": []}
```

## Architecture Rules (Non-Negotiable)

These prevent incorrect architecture representation — each reflects an ADR or project constraint:

1. **In-Process Call** for modules within Monolith — never REST (ADR-001)
2. **Auth and Notification** always Satellite — separate subgraph, REST API (ADR-001)
3. **IF-ID must match D-15** — INT-XXX/EXT-XXX consistent throughout (cross-doc integrity)
4. **API Gateway and Audit Log** NOT in 論理構成図 — mention in 2.4 and 3.1 only (diagram clarity)

## Diagram Conventions

Visual standards for consistency:

- **Style colors** per layer: FE `#e1f5ff`, target `#fff4e1`, linked `#fce4ec`, satellite `#f3e5f5`, data `#e8f5e9`
- **`autonumber`** in all sequenceDiagram
- **Section 4 技術・環境** is mandatory
