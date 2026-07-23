#!/usr/bin/env python3
"""Validate a Markdown performance-review working draft."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_HEADINGS = ("重点工作产出", "自评", "360° 环评")
SCORE_RE = re.compile(r"(建议档位|业务产出|字节范)[：:]\s*(E\+?|M\+?|M-|I|N|O|待判断)")


def validate(text: str) -> list[str]:
    issues: list[str] = []

    if "\\n" in text:
        issues.append("发现字面量 \\\\n，可能是在线文档写入产生的空块或转义错误")

    for heading in REQUIRED_HEADINGS:
        if not re.search(rf"^#+\s+.*{re.escape(heading)}", text, re.MULTILINE):
            issues.append(f"缺少章节：{heading}")

    if "待补证" not in text:
        issues.append("缺少待补证或口径说明")

    if "最终验收" not in text:
        issues.append("缺少最终验收清单")

    if "待改进的" in text:
        section = text.split("待改进的", 1)[1]
        section = re.split(r"^#{1,6}\s+", section, maxsplit=1, flags=re.MULTILINE)[0]
        has_numbered_point = bool(re.search(r"^\s*\d+[.)、]\s+", section, re.MULTILINE))
        has_no_issue = "暂无明确待改进项" in section
        if not has_numbered_point and not has_no_issue:
            issues.append("待改进项既未分点，也未明确写“暂无明确待改进项”")

    if not SCORE_RE.search(text):
        issues.append("未发现可识别的建议档位或评分字段")

    placeholder_terms = (
        "考核周期",
        "YYYY",
        "被评估人",
        "字段",
        "事实",
        "缺口",
        "贡献点",
        "改进主题",
        "模块",
        "来源",
        "日期",
        "数量",
        "脱敏描述",
    )
    unresolved_placeholders = sorted(
        {
            match
            for match in re.findall(r"\[[^\]\n]{1,40}\]", text)
            if any(term in match for term in placeholder_terms)
        }
    )
    if unresolved_placeholders:
        preview = "、".join(unresolved_placeholders[:5])
        issues.append(f"仍有模板占位符：{preview}")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path, help="Markdown 工作稿路径")
    args = parser.parse_args()

    if not args.draft.is_file():
        print(f"ERROR: 文件不存在：{args.draft}", file=sys.stderr)
        return 2

    issues = validate(args.draft.read_text(encoding="utf-8"))
    if issues:
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("OK: 工作稿结构校验通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
