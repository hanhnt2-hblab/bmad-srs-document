#!/usr/bin/env python3
"""Tests for validate-d02.py"""

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from importlib.util import spec_from_file_location, module_from_spec

spec = spec_from_file_location(
    "validate_d02",
    Path(__file__).parent.parent / "validate-d02.py",
)
mod = module_from_spec(spec)
spec.loader.exec_module(mod)
validate = mod.validate


MINIMAL_VALID = """---
title: 'D-02 要件定義書'
---

## 1. 機能概要
Test

## 2. ユーザーストーリー
Test

## 3. 機能要件

| ID | 要件 | 優先度 |
| --- | --- | --- |
| FR-MDM-001 | System SHALL allow creation. | Must |

## 4. 非機能要件
Test

## 5. UI/UX要件
Test

## 6. ビジネスルール

| ID | ルール |
| --- | --- |
| BR-MDM-001 | Code must be unique. |

## 7. 連携ポイント
Test

## 8. スコープ外
Test

## 改訂履歴

| 日付 | バージョン | 改訂内容 | 担当者 |
| --- | --- | --- | --- |
| 2026-04-24 | 1.0 | 初版作成 | TBD |
"""


def test_valid_document():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(MINIMAL_VALID)
        f.flush()
        result = validate(f.name)
    assert result["sections_found"] == 8
    assert result["fr_count"] == 1
    assert result["br_count"] == 1
    assert result["by_severity"]["critical"] == 0


def test_missing_sections():
    content = "# D-02\n\n## 1. 機能概要\nTest\n"
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(content)
        f.flush()
        result = validate(f.name)
    assert result["sections_found"] == 1
    assert result["by_severity"]["critical"] >= 7  # 7 missing sections


def test_duplicate_fr():
    content = MINIMAL_VALID + "\n| FR-MDM-001 | Duplicate | Must |\n"
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(content)
        f.flush()
        result = validate(f.name)
    assert any(f["id"] == "fr_duplicate" for f in result["findings"])


def test_vague_words():
    content = MINIMAL_VALID.replace(
        "System SHALL allow creation.",
        "System SHALL be fast and easy to use.",
    )
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(content)
        f.flush()
        result = validate(f.name)
    assert any("vague" in f["id"] for f in result["findings"])


def test_login_adr007():
    content = MINIMAL_VALID.replace(
        "System SHALL allow creation.",
        "System SHALL provide ログイン functionality.",
    )
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(content)
        f.flush()
        result = validate(f.name)
    assert any("login_ref" in f["id"] for f in result["findings"])


def test_file_not_found():
    result = validate("/nonexistent/path.md")
    assert "error" in result


if __name__ == "__main__":
    test_valid_document()
    test_missing_sections()
    test_duplicate_fr()
    test_vague_words()
    test_login_adr007()
    test_file_not_found()
    print("All tests passed!")
