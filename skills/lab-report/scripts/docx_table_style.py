#!/usr/bin/env python3
"""Apply lab-report table styles to DOCX tables.

This helper is intentionally narrow: use it for chip truth tables that must
render as three-line tables.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from docx import Document
from docx.table import _Cell, Table
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


BORDER_TAGS = ("top", "left", "bottom", "right", "insideH", "insideV")


def _border_element(tag: str, value: str, size: str = "8", color: str = "000000") -> OxmlElement:
    el = OxmlElement(f"w:{tag}")
    el.set(qn("w:val"), value)
    el.set(qn("w:sz"), size)
    el.set(qn("w:space"), "0")
    el.set(qn("w:color"), color)
    return el


def _set_table_borders(table, borders: dict[str, tuple[str, str] | None]) -> None:
    tbl_pr = table._tbl.tblPr
    tbl_borders = tbl_pr.find(qn("w:tblBorders"))
    if tbl_borders is None:
        tbl_borders = OxmlElement("w:tblBorders")
        tbl_pr.append(tbl_borders)
    for tag in BORDER_TAGS:
        existing = tbl_borders.find(qn(f"w:{tag}"))
        if existing is not None:
            tbl_borders.remove(existing)
        spec = borders.get(tag)
        if spec is None:
            tbl_borders.append(_border_element(tag, "nil", "0"))
        else:
            value, size = spec
            tbl_borders.append(_border_element(tag, value, size))


def _set_cell_borders(cell, borders: dict[str, tuple[str, str] | None]) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_borders = tc_pr.find(qn("w:tcBorders"))
    if tc_borders is None:
        tc_borders = OxmlElement("w:tcBorders")
        tc_pr.append(tc_borders)
    for tag in ("top", "left", "bottom", "right"):
        existing = tc_borders.find(qn(f"w:{tag}"))
        if existing is not None:
            tc_borders.remove(existing)
        spec = borders.get(tag)
        if spec is None:
            tc_borders.append(_border_element(tag, "nil", "0"))
        else:
            value, size = spec
            tc_borders.append(_border_element(tag, value, size))


def _set_percent_width(table, pct: int = 100) -> None:
    tbl_pr = table._tbl.tblPr
    tbl_ws = tbl_pr.findall(qn("w:tblW"))
    if not tbl_ws:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
        tbl_ws = [tbl_w]
    for tbl_w in tbl_ws:
        tbl_w.set(qn("w:type"), "pct")
        tbl_w.set(qn("w:w"), str(pct * 50))


def apply_three_line_table(table) -> None:
    """Apply three-line formatting to a python-docx table object."""
    if not table.rows:
        raise ValueError("three-line table requires at least one row")
    _set_percent_width(table, 100)
    _set_table_borders(
        table,
        {
            "top": ("single", "12"),
            "left": None,
            "bottom": ("single", "12"),
            "right": None,
            "insideH": None,
            "insideV": None,
        },
    )
    for row in table.rows:
        for cell in row.cells:
            _set_cell_borders(cell, {"top": None, "left": None, "bottom": None, "right": None})
    for cell in table.rows[0].cells:
        _set_cell_borders(cell, {"top": ("single", "12"), "left": None, "bottom": ("single", "8"), "right": None})
    for cell in table.rows[-1].cells:
        _set_cell_borders(cell, {"top": None, "left": None, "bottom": ("single", "12"), "right": None})


def iter_all_tables(container) -> list[Table]:
    """Return all tables, including tables nested inside cells, in document order."""
    found: list[Table] = []
    for table in container.tables:
        found.append(table)
        for row in table.rows:
            for cell in row.cells:
                if isinstance(cell, _Cell):
                    found.extend(iter_all_tables(cell))
    return found


def parse_indexes(value: str) -> list[int]:
    indexes: list[int] = []
    for part in value.split(","):
        part = part.strip()
        if not part:
            continue
        indexes.append(int(part))
    return indexes


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply three-line formatting to DOCX chip truth tables.")
    parser.add_argument("input_docx")
    parser.add_argument("--out", required=True)
    parser.add_argument("--indexes", required=True, help="Comma-separated zero-based table indexes to format.")
    args = parser.parse_args()

    doc = Document(args.input_docx)
    indexes = parse_indexes(args.indexes)
    if not indexes:
        raise SystemExit("--indexes must name at least one table")
    tables = iter_all_tables(doc)
    for index in indexes:
        if index < 0 or index >= len(tables):
            raise SystemExit(f"table index out of range: {index}; document has {len(tables)} tables")
        apply_three_line_table(tables[index])
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
