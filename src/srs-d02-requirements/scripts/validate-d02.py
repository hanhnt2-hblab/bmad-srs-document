#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# ///
"""
Deterministic validation for D-02 要件定義書.
Checks section presence, FR/BR ID format, markdown table format, and 改訂履歴.
Outputs JSON for LLM Validate mode to consume — saves ~1,500-2,500 tokens
by offloading mechanical checks.

Usage: python3 scripts/validate-d02.py <path-to-d02.md> [-o output.json]
"""

import json
import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = [
    ("1. 機能概要", "section_1"),
    ("2. ユーザーストーリー", "section_2"),
    ("3. 機能要件", "section_3"),
    ("4. 非機能要件", "section_4"),
    ("5. UI/UX要件", "section_5"),
    ("6. ビジネスルール", "section_6"),
    ("7. 連携ポイント", "section_7"),
    ("8. スコープ外", "section_8"),
]

FR_PATTERN = re.compile(r"FR-[A-Z]{2,10}-\d{3}")
BR_PATTERN = re.compile(r"BR-[A-Z]{2,10}-\d{3}")
TABLE_SEP_BAD = re.compile(r"\| -{4,} \|")  # overly padded separators
VAGUE_WORDS = re.compile(
    r"\b(fast|quick|easy|intuitive|user-friendly|simple|efficient|nhanh|dễ dùng)\b",
    re.IGNORECASE,
)


def validate(filepath: str) -> dict:
    path = Path(filepath)
    if not path.exists():
        return {"error": f"File not found: {filepath}"}

    content = path.read_text(encoding="utf-8")
    lines = content.split("\n")
    findings = []

    # --- Section presence ---
    for section_name, section_id in REQUIRED_SECTIONS:
        if section_name not in content:
            findings.append({
                "category": "completeness",
                "severity": "critical",
                "id": section_id,
                "message": f"Missing required section: {section_name}",
            })

    # --- 改訂履歴 ---
    if "改訂履歴" not in content:
        findings.append({
            "category": "completeness",
            "severity": "warning",
            "id": "revision_history",
            "message": "Missing 改訂履歴 section",
        })

    # --- FR ID format ---
    fr_ids = FR_PATTERN.findall(content)
    fr_unique = set(fr_ids)
    if len(fr_ids) != len(fr_unique):
        dupes = [fid for fid in fr_unique if fr_ids.count(fid) > 1]
        findings.append({
            "category": "id_format",
            "severity": "critical",
            "id": "fr_duplicate",
            "message": f"Duplicate FR IDs: {', '.join(dupes)}",
        })

    # --- BR ID format ---
    br_ids = BR_PATTERN.findall(content)
    br_unique = set(br_ids)
    if len(br_ids) != len(br_unique):
        dupes = [bid for bid in br_unique if br_ids.count(bid) > 1]
        findings.append({
            "category": "id_format",
            "severity": "warning",
            "id": "br_duplicate",
            "message": f"Duplicate BR IDs: {', '.join(dupes)}",
        })

    # --- Vague words in FR section ---
    in_fr_section = False
    for i, line in enumerate(lines, 1):
        if "3. 機能要件" in line:
            in_fr_section = True
        elif re.match(r"^##\s+\d+\.", line) and "3." not in line:
            in_fr_section = False
        if in_fr_section:
            matches = VAGUE_WORDS.findall(line)
            if matches:
                findings.append({
                    "category": "testability",
                    "severity": "warning",
                    "id": f"vague_line_{i}",
                    "message": f"Line {i}: Vague word(s) in FR section: {', '.join(matches)}",
                })

    # --- Markdown table format ---
    for i, line in enumerate(lines, 1):
        if TABLE_SEP_BAD.search(line):
            findings.append({
                "category": "format",
                "severity": "info",
                "id": f"table_sep_{i}",
                "message": f"Line {i}: Table separator should use '| --- |' (no extra padding)",
            })

    # --- Login/logout in FR (ADR-007) ---
    login_pattern = re.compile(r"(login|logout|ログイン|ログアウト|đăng nhập|đăng xuất)", re.IGNORECASE)
    for i, line in enumerate(lines, 1):
        if login_pattern.search(line) and "PLATFORM" not in line and "スコープ外" not in line:
            findings.append({
                "category": "adr_compliance",
                "severity": "critical",
                "id": f"login_ref_{i}",
                "message": f"Line {i}: Login/logout reference outside PLATFORM scope (ADR-007)",
            })

    return {
        "file": filepath,
        "fr_count": len(fr_unique),
        "br_count": len(br_unique),
        "sections_found": sum(1 for s, _ in REQUIRED_SECTIONS if s in content),
        "sections_required": len(REQUIRED_SECTIONS),
        "findings_count": len(findings),
        "by_severity": {
            "critical": sum(1 for f in findings if f["severity"] == "critical"),
            "warning": sum(1 for f in findings if f["severity"] == "warning"),
            "info": sum(1 for f in findings if f["severity"] == "info"),
        },
        "findings": findings,
    }


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(
        description="Deterministic validation for D-02 要件定義書. "
        "Checks section presence, FR/BR ID format, vague words, "
        "markdown table format, and ADR-007 login/logout compliance.",
    )
    parser.add_argument("filepath", help="Path to the D-02 markdown file")
    parser.add_argument("-o", "--output", help="Write JSON results to this file instead of stdout")
    args = parser.parse_args()

    result = validate(args.filepath)
    output = json.dumps(result, ensure_ascii=False, indent=2)

    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"Results written to {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
