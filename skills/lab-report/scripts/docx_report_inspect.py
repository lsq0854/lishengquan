#!/usr/bin/env python3
"""Inspect a DOCX report template or guide and print structural JSON.

This script is read-only. It helps locate exact report-table anchors before
generation so the agent does not infer table indexes or field labels.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from docx import Document


def cell_text(cell) -> str:
    return cell.text.replace("\n", " | ").strip()


def inspect_docx(path: Path) -> dict:
    doc = Document(str(path))
    paragraphs = []
    for index, paragraph in enumerate(doc.paragraphs):
        text = paragraph.text.strip()
        if text:
            paragraphs.append(
                {
                    "index": index,
                    "style": paragraph.style.name if paragraph.style else "",
                    "text": text,
                }
            )

    tables = []
    for table_index, table in enumerate(doc.tables):
        rows = []
        anchors = []
        for row_index, row in enumerate(table.rows):
            values = [cell_text(cell) for cell in row.cells]
            joined = " ".join(values)
            for anchor in ("实验名称", "评定成绩", "实验目的", "实验结果", "实验心得"):
                if anchor in joined and anchor not in anchors:
                    anchors.append(anchor)
            rows.append({"index": row_index, "cells": values})
        tables.append(
            {
                "index": table_index,
                "rows": len(table.rows),
                "cols": len(table.columns),
                "style": table.style.name if table.style else "",
                "anchors": anchors,
                "preview_rows": rows[:8],
            }
        )

    sections = []
    for section_index, section in enumerate(doc.sections):
        sections.append(
            {
                "index": section_index,
                "page_width": section.page_width,
                "page_height": section.page_height,
                "top_margin": section.top_margin,
                "bottom_margin": section.bottom_margin,
                "left_margin": section.left_margin,
                "right_margin": section.right_margin,
            }
        )

    return {
        "path": str(path),
        "paragraph_count": len(doc.paragraphs),
        "table_count": len(doc.tables),
        "sections": sections,
        "paragraphs": paragraphs[:120],
        "tables": tables,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect DOCX report structure.")
    parser.add_argument("docx", help="DOCX file to inspect")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON")
    args = parser.parse_args()

    report = inspect_docx(Path(args.docx))
    print(json.dumps(report, ensure_ascii=False, indent=2 if args.pretty else None))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
