#!/usr/bin/env python3
"""Post-generate checks for lab-report DOCX files."""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

from docx import Document
from docx.table import _Cell, Table
from lxml import etree


NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
W = NS["w"]

FORBIDDEN_TEXT = ["TBD", "to be filled", "TODO: pic", "[插入图片]", "......"]
IMAGE_PLACEHOLDER_RE = re.compile(r"^\[图\d+-\d+ 请插入[^]]+\]$")
TABLE_CAPTION_RE = re.compile(r"表(\d+)-(\d+)")
FIGURE_PLACEHOLDER_RE = re.compile(r"\[图(\d+)-(\d+) 请插入[^]]+\]")


def read_docx_xml(path: Path) -> etree._Element:
    with zipfile.ZipFile(path) as package:
        bad = package.testzip()
        if bad is not None:
            raise ValueError(f"corrupt DOCX member: {bad}")
        return etree.fromstring(package.read("word/document.xml"))


def iter_all_tables(container) -> list[Table]:
    tables: list[Table] = []
    for table in container.tables:
        tables.append(table)
        for row in table.rows:
            for cell in row.cells:
                if isinstance(cell, _Cell):
                    tables.extend(iter_all_tables(cell))
    return tables


def document_text(doc: Document) -> str:
    parts: list[str] = []
    for paragraph in doc.paragraphs:
        parts.append(paragraph.text)
    for table in iter_all_tables(doc):
        for row in table.rows:
            seen_cells: set[int] = set()
            for cell in row.cells:
                cell_id = id(cell._tc)
                if cell_id in seen_cells:
                    continue
                seen_cells.add(cell_id)
                parts.append(cell.text)
    return "\n".join(parts)


def paragraph_texts(doc: Document) -> list[str]:
    texts: list[str] = []
    for paragraph in doc.paragraphs:
        texts.append(paragraph.text.strip())
    for table in iter_all_tables(doc):
        for row in table.rows:
            seen_cells: set[int] = set()
            for cell in row.cells:
                cell_id = id(cell._tc)
                if cell_id in seen_cells:
                    continue
                seen_cells.add(cell_id)
                for paragraph in cell.paragraphs:
                    texts.append(paragraph.text.strip())
    return [text for text in texts if text]


def get_table_borders(root: etree._Element, index: int) -> dict[str, str | None]:
    tables = root.xpath("//w:tbl", namespaces=NS)
    if index < 0 or index >= len(tables):
        raise IndexError(f"table index out of range: {index}; document has {len(tables)} tables")
    borders: dict[str, str | None] = {}
    for element in tables[index].xpath("./w:tblPr/w:tblBorders/*", namespaces=NS):
        borders[etree.QName(element).localname] = element.get(f"{{{W}}}val")
    return borders


def is_three_line_table(root: etree._Element, index: int) -> bool:
    borders = get_table_borders(root, index)
    return (
        borders.get("top") not in (None, "nil", "none")
        and borders.get("bottom") not in (None, "nil", "none")
        and borders.get("insideV") in ("nil", "none")
        and borders.get("left") in ("nil", "none")
        and borders.get("right") in ("nil", "none")
    )


def pct_table_count(root: etree._Element) -> tuple[int, int]:
    tables = root.xpath("//w:tbl", namespaces=NS)
    pct = 0
    for table in tables:
        widths = table.xpath("./w:tblPr/w:tblW", namespaces=NS)
        if widths and all(width.get(f"{{{W}}}type") == "pct" for width in widths):
            pct += 1
    return pct, len(tables)


def duplicate_numbers(items: list[tuple[str, str]]) -> list[str]:
    counts: dict[str, int] = {}
    for major, minor in items:
        key = f"{major}-{minor}"
        counts[key] = counts.get(key, 0) + 1
    return sorted(key for key, count in counts.items() if count > 1)


def collect_image_placeholders(text: str) -> list[str]:
    return re.findall(r"\[图\d+-\d+ 请插入[^]]+\]", text)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check generated lab-report DOCX quality rules.")
    parser.add_argument("docx")
    parser.add_argument(
        "--truth-table-indexes",
        default="",
        help="Comma-separated zero-based table indexes that must be three-line chip truth tables.",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON report.")
    args = parser.parse_args()

    path = Path(args.docx)
    doc = Document(str(path))
    root = read_docx_xml(path)
    text = document_text(doc)
    errors: list[str] = []
    warnings: list[str] = []

    pct, total = pct_table_count(root)
    if pct != total:
        errors.append(f"tables must use percentage width: {pct}/{total} tables are pct")

    for forbidden in FORBIDDEN_TEXT:
        if forbidden in text:
            errors.append(f"forbidden final placeholder present: {forbidden}")

    for placeholder in collect_image_placeholders(text):
        if not IMAGE_PLACEHOLDER_RE.match(placeholder):
            errors.append(f"invalid image placeholder: {placeholder}")

    paragraphs = paragraph_texts(doc)
    table_numbers = []
    for paragraph in paragraphs:
        match = re.match(r"^表(\d+)-(\d+)", paragraph)
        if match:
            table_numbers.append(match.groups())
    figure_numbers = FIGURE_PLACEHOLDER_RE.findall(text)
    duplicate_tables = duplicate_numbers(table_numbers)
    duplicate_figures = duplicate_numbers(figure_numbers)
    if duplicate_tables:
        errors.append("duplicate table numbers: " + ", ".join(duplicate_tables))
    if duplicate_figures:
        errors.append("duplicate figure numbers: " + ", ".join(duplicate_figures))

    if "【请填入实测值】" in text:
        warnings.append("unknown measured data placeholders remain: 【请填入实测值】")

    indexes = [int(x.strip()) for x in args.truth_table_indexes.split(",") if x.strip()]
    for index in indexes:
        if not is_three_line_table(root, index):
            errors.append(f"chip truth table is not three-line formatted: table index {index}")

    report = {
        "docx": str(path),
        "tables": total,
        "percentage_width_tables": pct,
        "truth_table_indexes": indexes,
        "errors": errors,
        "warnings": warnings,
    }
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"DOCX: {path}")
        print(f"Tables using percentage width: {pct}/{total}")
        for warning in warnings:
            print(f"WARNING: {warning}")
        for error in errors:
            print(f"ERROR: {error}")
        if not errors:
            print("OK")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
