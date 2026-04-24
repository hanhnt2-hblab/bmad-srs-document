---
name: create
description: Create mode — produce D-15 外部・連携IF設計書
---

# Create Mode — D-15 外部・連携IF設計書

**Goal:** Document every integration point with precise IF-IDs, direction, timing, and error handling.

**Language:** Document in `{document_output_language}`. Communicate in `{communication_language}`.

## Step 1: Initialize & Load Context

1. **D-10 Architecture (required)** — Read `{planning_artifacts}/D-10_システム構成図.md`. Extract 連携システム table (section 3.2) and システム連携図 IF-IDs. **If D-10 does not exist:** STOP and inform user that D-10 must be created first (`srs-d10-system-architecture`). Do not proceed without D-10 — IF-IDs would be inconsistent.
2. **D-02 Requirements** — Extract integration-related FR and functional scope.
3. **Brownfield** — Read `api-contracts.md` from `bmad-document-project` output if exists.

Create output with frontmatter including `last_completed_section` tracking.

## Step 2: Gather & Generate

**1. 概要** — Purpose, ドキュメント範囲 (what's excluded), 参照元 (D-02, D-10).

**2. I/F一覧** — 7-column table (mandatory):

| IF-ID | I/F名 | 連携モジュール/システム | 方式 | 同期/非同期 | 方向 | トレーサビリティ |
| --- | --- | --- | --- | --- | --- | --- |

Direction values: `送信`, `受信`, `双方向`. 備考 after table explaining INT/EXT and special per-IF logic.

**3. I/F詳細仕様** — Per IF, bullet-point format:
- INT (internal): IF-ID, 概要, 連携**モジュール**, 連携方式 (In-Process Call), 呼び出しタイミング (per feature F-XX)
- EXT (external/satellite): IF-ID, 概要, 連携**システム**, 連携方式 (REST API), 呼び出しタイミング
- Bidirectional: add 方向 field, split timing by send/receive

**4. 連携フロー** — Step-by-step scenarios with IF-IDs for complex flows.

**5. エラー処理** — 2-column table (IF-ID, エラー時の動作) covering ALL interfaces.

**改訂履歴** at end.

Update `last_completed_section` progressively.

## Step 3: Finalize

1. Cross-check IF-IDs with D-10 section 3.2
2. Verify every INT/EXT classification
3. Update frontmatter: `status: 'complete'`, `updated: '{date}'`
4. Recommend next: **D-19 Entity List** or **D-14 Screen Spec**

**Headless mode:** If `--headless`, proceed without user interaction. Derive all IFs from D-10 + D-02. Output JSON:
```json
{"mode": "headless", "output": "{path}", "int_count": 0, "ext_count": 0, "tbd_count": 0, "warnings": []}
```

## Rules (Non-Negotiable)

1. **INT** = same Modular Monolith (In-Process Call). **EXT** = Satellite or external system (REST/CSV)
2. **Auth and Notification** are always EXT (Satellite Microservice)
3. **I/F一覧 must have 7 columns** — トレーサビリティ required
4. **連携モジュール vs 連携システム** — use correct field name per INT/EXT
5. **Bidirectional** must add 方向 field and split timing
6. **Only document systems from project docs** — do not invent new external systems
7. **Bulk API** mention when list-fetching from MDM (internal Bulk method, not REST)
