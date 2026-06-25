#!/usr/bin/env python3
"""Generate truth tables for supported logic functions."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path


SUPPORTED = {"and", "or", "not", "nand", "nor", "xor"}


def evaluate(logic: str, bits: tuple[int, ...]) -> int:
    if logic == "and":
        return int(all(bits))
    if logic == "or":
        return int(any(bits))
    if logic == "not":
        if len(bits) != 1:
            raise ValueError("not requires exactly one input")
        return int(not bits[0])
    if logic == "nand":
        return int(not all(bits))
    if logic == "nor":
        return int(not any(bits))
    if logic == "xor":
        return sum(bits) % 2
    raise ValueError(f"unsupported logic: {logic}")


def generate(logic: str, inputs: list[str]) -> list[dict[str, int]]:
    if logic not in SUPPORTED:
        raise ValueError(f"unsupported logic: {logic}")
    rows: list[dict[str, int]] = []
    for bits in itertools.product([0, 1], repeat=len(inputs)):
        row = dict(zip(inputs, bits))
        row["Y"] = evaluate(logic, bits)
        rows.append(row)
    return rows


def load_chip(path: Path, chip: str) -> tuple[str, list[str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if chip not in data:
        raise KeyError(f"chip not found: {chip}")
    item = data[chip]
    logic = item.get("truth_table_logic")
    inputs = item.get("inputs")
    if not isinstance(logic, str):
        raise ValueError(f"missing truth_table_logic for {chip}")
    if not isinstance(inputs, list) or not all(isinstance(x, str) for x in inputs):
        raise ValueError(f"missing inputs for {chip}")
    return logic, inputs


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate truth tables for lab reports.")
    parser.add_argument("--logic", choices=sorted(SUPPORTED))
    parser.add_argument("--inputs", nargs="+")
    parser.add_argument("--chip")
    parser.add_argument(
        "--db",
        default=str(Path(__file__).with_name("chip_knowledge.json")),
        help="Path to chip_knowledge.json",
    )
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown")
    args = parser.parse_args()

    if args.chip:
        logic, inputs = load_chip(Path(args.db), args.chip)
    else:
        if not args.logic or not args.inputs:
            parser.error("provide --chip or both --logic and --inputs")
        logic = args.logic
        inputs = args.inputs

    rows = generate(logic, inputs)

    if args.format == "json":
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0

    headers = [*inputs, "Y"]
    print("| " + " | ".join(headers) + " |")
    print("| " + " | ".join(["---"] * len(headers)) + " |")
    for row in rows:
        print("| " + " | ".join(str(row[h]) for h in headers) + " |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
