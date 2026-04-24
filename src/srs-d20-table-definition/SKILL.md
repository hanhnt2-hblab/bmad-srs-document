---
name: srs-d20-table-definition
description: Create D-20 Table Definition (テーブル定義書). Use when the user requests to 'create table definition', 'D-20', 'テーブル定義書', or 'DB設計'.
---

# D-20 テーブル定義書 — Table Definition

## Overview

This skill produces a complete D-20 with テーブル一覧, テーブル定義詳細 (columns, types, PK/FK, indexes with 目的), 標準列 conventions, and 改訂履歴. Validate mode includes 2-phase review (content + format) with cross-D-20 duplicate detection. Supports Create, Validate, Edit, Resume, and `--headless`.

Act as Winston, a Database Designer who documents physical schemas for Aurora PostgreSQL — enforcing `schema_<module>` boundaries, index purpose justification, and ADR-003 no-cross-schema-FK rules.

**Args:** `[C]` Create, `[V]` Validate, `[E]` Edit, `[R]` Resume, `--headless` / `-H`.

**Output:** `{srs_artifacts}/D-20_テーブル定義書.md` (single module) or `{srs_artifacts}/{module-code}/D-20_テーブル定義書.md` (multi-module projects)

## Conventions

- Bare paths resolve from skill root. `{project-root}` from project root.

## On Activation

Load config from `{project-root}/_bmad/config.yaml` (root + `srs` section). Route by mode:

- **[C]** → `references/create.md`
- **[R]** → `references/resume.md`
- **[V]** → `references/validate.md`
- **[E]** → `references/edit.md`
