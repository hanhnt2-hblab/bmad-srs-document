---
title: 'D-02 要件定義書'
workflowType: 'srs-d02'
status: 'draft'
last_completed_section: 'none'
created: ''
updated: ''
inputs: []
---

# D-02 要件定義書

## 改訂履歴

| 日付 | バージョン | 改訂内容 | 担当者 |
| --- | --- | --- | --- |
| YYYY-MM-DD | 1.0 | 初版作成 | TBD |

## 1. 機能概要

- **機能名 / ユースケース**: {feature name}
- **対象サブシステム**: {sub-system code}
- **ビジネス目標**: {business goal}
- **主アクター**: {primary actor}
- **関連アクター**: {secondary actors}
- **影響サブシステム**: {affected sub-systems}

## 2. ユーザーストーリー

### US-{SUB}-001: {story title}

**As a** {actor}, **I want to** {action} **so that** {business value}.

**Acceptance Criteria:**
- **Given** {precondition} **When** {action} **Then** {expected result}

**Priority:** Must Have / Should Have / Nice to Have

## 3. 機能要件

| ID | 要件 | 優先度 |
| --- | --- | --- |
| FR-{SUB}-001 | {system} SHALL {requirement}. | Must |

## 4. 非機能要件

- 共通NFRドキュメントを参照: {reference}
- 本機能固有のNFR:
  - {specific NFR if different from common}

## 5. UI/UX要件

- **画面フロー**: {screen flow description}
- **バリデーションルール**: {validation rules per input}
- **エッジケース・エラー状態**: {edge cases and error states}

## 6. ビジネスルール

| ID | ルール |
| --- | --- |
| BR-{SUB}-001 | {business rule} |

## 7. 連携ポイント

| 連携先 | 方式 | 内容 |
| --- | --- | --- |
| {sub-system / external system} | {API / In-Process Call / CSV} | {what data, why} |

## 8. スコープ外

- {explicitly excluded items}
- {deferred to later phase items — mark as "Phase 2 予定"}
