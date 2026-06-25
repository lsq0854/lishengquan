---
name: lab-report
description: 轻量级中国高校/高职工科实验报告自动生成。Use when the user provides a Word report template, experiment guide, completed sample, or asks to generate/complete/批量生成实验报告 for data-structure, programming, algorithm, digital logic, analog, physics, or general engineering labs. Preserves school templates, fills report bodies from source documents, keeps unknown measured data/screenshots as placeholders, and outputs Word/WPS-compatible `.docx` files.
---

# Lab Report

## Purpose

Generate complete Chinese-format engineering lab reports as `.docx` files. Use the document skill for `.docx` reading, creation, editing, rendering, and visual verification. Prefer a lightweight, template-preserving workflow for course lab reports; use chip-specific workflows only when source files actually require chip facts, truth tables, or circuit verification.

## Required Resources

- Read `references/report_patterns.md` when generating chapter text, deciding Mode A/Mode B/Mode C/Mode L, or placing image/table placeholders.
- Read `references/lightweight_reports.md` when the user provides a school Word template plus an experiment guide for programming, data-structure, algorithm, or general course labs, or asks to repeat a prior template-preserving report workflow.
- Read `references/finished_reference_patterns.md` when the user provides a completed report as a reference sample, asks to "参考成品", or provides an Experiment 7 rocket-countdown report sample.
- Read `references/chip_knowledge_format.md` before adding or editing chip database entries.
- Use `scripts/chip_knowledge.json` for chip facts. If a required chip is absent or a field is missing, ask the user for a verified source or mark the relevant generated text with `[AI推理，请验证]` only when the user explicitly allows inference for that run.
- Use source manuals copied under `references/datasheets/` when a JSON field needs verification.
- Run `scripts/truth_table.py` for deterministic truth tables for supported logic functions.
- Use `scripts/docx_table_style.py` to apply or audit three-line formatting for all chip truth tables in generated `.docx` reports.
- Run `scripts/report_postcheck.py` after DOCX generation to audit placeholders, table widths, figure/table numbering, and chip truth-table three-line formatting.
- Run `scripts/docx_report_inspect.py` when a DOCX template has multiple report blocks or when exact table/field anchors must be located before editing.

## Workflow

### Step 0: Collect Inputs

Collect the following before generation. Use placeholders only for missing report metadata and unknown measured data:

- Template `.docx`, if provided.
- Finished reference `.docx`, if provided. Extract reusable structure and wording rules from it, but do not copy personal metadata or measured observations unless the user explicitly says those values are target-report data.
- Experiment title.
- Student name, student ID, class, date, location, and instructor. If absent, use `【姓名】`, `【学号】`, `【班级】`, `【日期】`, `【地点】`, and `【教师】`.
- Experiment list: chips, devices, modules, and test items. Extract exact names from template text or user files; if not present, ask the user.
- Data source: if measured data exists, insert it; if absent, use `【请填入实测值】`.

Never fabricate measured data, simulation screenshots, physical photos, or observed values. For programming labs, never fabricate compile output, run screenshots, personal debugging notes, or handwritten心得.

### Step 1: Parse Template First

When a template or finished reference exists, invoke the document skill's reading route and extract the exact structure before generating:

- Section numbering and order, including forms such as `一、`, `（一）`, `1.`, and `(1)`.
- Heading, body, table, and image-caption styles.
- Page size, margins, headers, footers, and cover layout.
- Special elements such as `评定成绩`, handwritten regions, repeated form fields, and appendix areas.
- Template-preserving report blocks: rows/cells for `实验名称`, student metadata, instructor, body prompt, and `评定成绩`.
- Completed-reference patterns, including reusable table/figure numbering, report-facing pin labels, nested table layout, and analysis paragraph structure.

Copy template styles instead of applying assumed defaults. If the template style cannot be extracted, report the missing information and ask for a readable template or user-confirmed formatting rules.

### Step 2: Choose Generation Mode

Use Mode A when at least one complete example exists in the template. A complete example has full text and usable data for theory, simulation, and experiment verification sections, or a complete truth table and result analysis paragraph.

Use Mode B when the template only contains section titles, empty table headers, brief prompts, or markers such as `......`, `...`, and `略`.

Use Mode C when the user requests multiple experiments or multiple reports. Parse the template once, then repeat Mode A or Mode B for each experiment. Name outputs as `[实验序号]_[实验简称].docx` unless the user specifies exact filenames.

Use Mode L when the template already contains a per-experiment report table or block and the guide supplies chapter content, tasks, code, test cases, or thinking questions. Mode L is the default for data-structure, programming, algorithm, and general course reports. Copy the exact report block, preserve metadata and scoring areas, and replace only the body/content region.

### Step 3: Mode A - Copy Example Pattern

Extract sentence patterns, table structure, figure numbering, table numbering, and analysis phrasing from the complete example. Replace only the variables that are justified by extracted text, chip database facts, truth-table output, or user-provided data.

For each unfilled item:

1. Lookup chip facts in `scripts/chip_knowledge.json`.
2. Derive truth tables with `scripts/truth_table.py` when the chip has a supported `truth_table_logic`.
3. Reuse the example's section pattern for theory, Multisim simulation, experiment verification, and analysis.
4. Increment figure and table numbers according to the template's exact numbering pattern.
5. Regenerate figure and table numbering when the example or finished reference has duplicate caption numbers or stale paragraph references.
6. Use `【请填入实测值】` for unknown measured values.

### Step 4: Mode B - Generate From Scratch

Identify the experiment type from the exact user title and documents:

- Logic chip function test: logic gates, gate circuits, 74LS, CD45, function test.
- Digital system design: countdown, counter, decoder display, system design.
- Analog circuit: amplifier, op amp, filter, analog electronics.
- Physics experiment: college physics, mechanics, optics, electromagnetism.
- Programming/course lab: data structures, algorithms, C/C++/Python/Java experiments, software tools, database, operating systems, networks.

Use the chapter rules in `references/report_patterns.md`. Preserve any existing principle or requirement text in the template and extend it only where the source material supports the expansion.

### Step 4L: Mode L - Template-Preserving Lightweight Report

Use `references/lightweight_reports.md`. Locate the exact experiment block by extracted text, not by memory. Preserve the outer template block, field rows, merged cells, borders, and `评定成绩` region. Replace only the large content/body cell unless the user provides metadata updates.

For code and tests, use exact identifiers, arrays, function names, and expected values from the guide. Remove source-code placeholders such as `TODO` only when the guide provides enough detail to complete the algorithm. Use `【请填入实测值】` for actual run results and screenshots that are not present in files.

### Step 5: Images, Tables, and Data

Use image placeholders only. The placeholder must be specific, centered, grey, and styled like the template's image caption. Valid examples:

- `[图X-X 请插入Multisim仿真截图]`
- `[图X-X 请插入实验连接照片]`
- `[图X-X 请插入电路原理图]`

Do not use vague markers such as `[插入图片]`, `图X-X`, or `TODO: pic`.

For tables, inherit the template's table style and use percentage widths for WPS compatibility. Chip truth tables and chip function truth tables must use three-line table formatting: top border, header separator, and bottom border only. Truth tables must use deterministic rows from supported logic functions. Unknown measured values must remain `【请填入实测值】`.

### Step 6: Format and Verify

After generating a `.docx`, run `scripts/report_postcheck.py` first, then run the document skill render-and-verify workflow when rendering tools are available. Verify:

- Body first-line indent and line spacing match the template.
- Tables do not split headers incorrectly and use WPS-compatible widths.
- Chip truth tables pass three-line table checks.
- Figure and table numbers are not duplicated.
- Paragraph references to figures and tables match the generated captions.
- No fake images or fake measurement data exist.
- No fake compile/run output exists.
- Heading levels do not skip unexpectedly.
- No blank pages are introduced.
- Formulas remain editable OOXML math rather than embedded screenshots.

### Hard Rules

- Always parse template styles before generating from a template.
- Prefer Mode A whenever a complete example exists.
- Mark every missing image with a specific Chinese placeholder.
- Mark unknown measured data with `【请填入实测值】`.
- Preserve editable formulas.
- Use three-line tables for every chip truth table.
- Never fabricate measured data, screenshots, physical photos, or observed values.
- Never fabricate program run output, compile status, or personal handwritten reflections.
- Never use `TBD`, `to be filled`, `略`, `...`, or vague image placeholders as final placeholders.
- Never overwrite template style with assumed formatting.
- For template-preserving reports, never rebuild the whole document when copying and editing the requested report block is sufficient.
