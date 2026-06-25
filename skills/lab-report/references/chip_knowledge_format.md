# Chip Knowledge Format

Store chip facts in `scripts/chip_knowledge.json`.

## JSON Shape

```json
{
  "CHIP_MODEL": {
    "name_cn": "中文名称",
    "name_en": "English datasheet title",
    "aliases": ["其他精确型号名"],
    "datasheet": "references/datasheets/example.pdf",
    "type": "logic_gate",
    "logic_name": "逻辑门名称",
    "expression": "Y=A·B",
    "inputs": ["A", "B"],
    "outputs": ["Y"],
    "truth_table_logic": "and",
    "mnemonic": "全1出1，有0出0",
    "pins": {
      "input": [],
      "output": [],
      "power": {},
      "pinout": {}
    },
    "mode_select_table": [],
    "truth_table": [],
    "features": [],
    "applications": [],
    "typical_faults": []
  }
}
```

## Required Rules

- Use exact chip model keys such as `74LS08`.
- Do not add pin numbers unless they were verified from a user-provided file, datasheet, or existing project source.
- Use an empty array or object for unavailable pin details.
- Put copied source manuals under `references/datasheets/` and store the exact relative path in `datasheet`.
- Preserve datasheet pin labels in `pins.pinout`; put active-low behavior in a separate field or note instead of changing the label spelling.
- Ask the user for a verified source before treating missing chip data as factual.
- If the user explicitly allows AI inference for a missing chip, mark generated report text with `[AI推理，请验证]`.

## Supported `truth_table_logic`

The bundled truth-table script supports:

- `and`
- `or`
- `not`
- `nand`
- `nor`
- `xor`

For counters, decoders, flip-flops, registers, op amps, and timers, use verified tables from source material or ask the user for the exact expected table.
