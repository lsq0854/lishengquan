# Report Patterns

## Routing

Use Mode A when the template contains a full example for one chip or experiment item. Extract and reuse the example's sentence patterns, figure/table numbering, table structure, and analysis style.

Use Mode B when all items are empty, abbreviated, or only contain headings and table headers.

Use Mode C when generating multiple reports. Parse the template once and reuse the extracted structure for each output.

Use Mode L for lightweight course-lab reports when the template already contains a per-experiment report table/block and the guide supplies objectives, principles, tasks, code, test cases, results, and thinking questions. Mode L is especially suitable for data-structure, algorithm, programming, and software-course labs.

When the user provides a completed report as a reference sample, also read `references/finished_reference_patterns.md`. Treat the completed report as a pattern source for layout, numbering, terminology, and analysis structure. Do not treat it as permission to copy personal metadata, measured observations, screenshots, or physical photos.

## Required Template Extraction

Extract these items from every provided template:

- Chapter numbering and order.
- Heading, body, table, and image-caption styles.
- Page size and margins.
- Cover structure, including table-cell field mapping or paragraph positions.
- Special regions such as `评定成绩`, page headers/footers, handwritten sections, and appendices.
- Per-experiment table/block anchors such as `实验名称`, metadata rows, merged body cells, and `评定成绩`.
- Completed-reference details when present: body-in-cover-table layout, nested table layout, figure/table captions, stale cross-references, duplicate caption numbers, and report-facing chip pin labels.

If a required style is unavailable from the file, ask the user for the exact style or a readable template.

## Mode A Pattern Extraction

From the full example, extract:

- Theory paragraph pattern, including variable positions for gate name, mnemonic, expression, and table number.
- Multisim paragraph pattern, including chip model, connection description, figure number, and table number.
- Experiment paragraph pattern, including socket wording, power wording, input/output wiring, figure number, and table number.
- Truth-table column names, row order, alignment, and border style.
- Chip truth-table border style must be normalized to three-line table formatting even when the example uses full-grid borders.
- Result-analysis pattern, including how input combinations are described and how conclusions are phrased.
- Figure and table numbering rules.
- Stale references and duplicate caption numbers in the example must be corrected during generation. Reuse the pattern, not the defect.

## Mode B Chapter Rules

### 实验目的

Generate about five items:

1. Familiarize with laboratory safety rules.
2. Master core device principles and usage.
3. Understand key circuit or system functions.
4. Use simulation software and instruments correctly.
5. Add an ideological education goal only when the template or user request requires it.

For programming, data-structure, and algorithm reports, extract purpose items from the guide first. Do not replace exact guide purpose text with generic lab-safety goals unless the template requires them.

### 实验原理

Preserve existing principle text. Add only relevant content:

- Core chip or device function and pin roles from the verified database.
- Editable formulas as OOXML math converted from LaTeX.
- System-level operation for design experiments.
- Programming-lab principles: exact algorithms, data structures, complexity formulas, input/output conventions, and required function names from the guide.

### Mode L Lightweight Course-Lab Pattern

Read `references/lightweight_reports.md` for the full workflow.

Preserve template blocks:

- Copy the exact report table/block for the requested experiment.
- Keep metadata rows and `评定成绩` unchanged.
- Replace only the body/content cell.
- Preserve template chapter order when present.

Fill body content from the guide:

- `一、实验目的`: use guide purpose text.
- `二、实验设备`: use template equipment if present; otherwise use software/dev environment named in the guide.
- `三、实验原理`: summarize guide principles and formulas.
- `四、实验内容及步骤`: include tasks, algorithm design, specific flowchart placeholders, and core code.
- `五、实验结果记录`: include guide test cases, expected outputs, data tables, and specific screenshot placeholders.
- `六、实验思考`: answer guide thinking questions when they are conceptual and source-backed.
- `实验心得`: leave handwritten prompt and blank area if required by template.

For programming reports:

- Preserve exact identifiers and test data from the guide.
- Do not leave `TODO` in final code blocks.
- Use `【请填入实测值】` for actual outputs absent from source files.
- Do not invent screenshots, compile logs, or personal debugging experience.

### 实验内容

For each logic chip or test item, generate:

- 理论计算: logic symbol placeholder, editable logic expression, and truth table.
- Multisim仿真验证: steps, a specific simulation screenshot placeholder, and simulation data table.
- 实验验证: wiring steps, a specific physical connection placeholder, and experiment data table with `【请填入实测值】` where data was not provided.

Suggested simulation steps:

```text
1）打开Multisim 14软件，创建新的设计。
2）在元件库中找出[芯片型号]芯片、输入开关、输出LED灯等元件，按照[芯片型号]芯片引脚图连接仿真验证电路。
3）改变输入状态，观察输出结果，记录数据。
```

Suggested experiment steps:

```text
1）将[芯片型号]插入实验台[N]P插座，注意集成块上的标记，不要插错。
2）将集成块Vcc端与电源+5V相连，GND与电源'地'相连。
3）选择其中一个[门类型]，将其[N]个输入端与逻辑开关相连，输出端Y与逻辑电平显示器相连。
4）根据输入端的不同状态组合，分别测出输出端的相应状态，并将结果填入表X-X中。
```

Replace bracketed terms only with values extracted from the template, user input, or verified chip data.

### System Design Experiments

Include these placeholders when relevant:

- `[图X-X 请插入整体系统逻辑框图]`
- `[图X-X 请插入电路原理图]`
- `[图X-X 请插入整体系统仿真图]`
- `[图X-X 请插入硬件实物图]`

Create a system test table only from provided requirements. If observed state data is absent, fill observation cells with `【请填入实测值】`.

For Experiment 7 rocket-countdown reports, use the finished-reference hierarchy when no stronger template rule overrides it:

- Chip function tests use `表7-1-n` and `图7-1-n`.
- System design uses `表7-2-n` and `图7-2-n`.
- Generate unique figure/table numbers across the whole report. If the reference sample repeats a number, continue to the next unused number.
- Align paragraph references with the final generated caption text.
- Preserve course-facing labels extracted from the template or reference, such as `CLR`, `LD`, `CPU`, `CPD`, `D3~D0`, `Q3~Q0`, and `BO`, while using verified database labels for source-backed chip facts.

### 实验结果分析

For Mode A, reuse the example's analysis pattern.

For Mode B, use four to six paragraphs:

- Functional completeness analysis.
- Timing or logic analysis.
- Fault and error analysis, using verified `typical_faults` entries.
- Engineering application and improvement analysis.
- Ideological reflection only when required by the template or user.
- Overall conclusion.

### 实验总结

If the template requires handwriting, generate only the heading and question prompts, then leave blank space.

If typed summary is allowed, generate about 300 Chinese characters covering encountered issues, solutions, personal learning, and improvement suggestions. Vary wording and angle between reports.

## Image Placeholder Rules

Use specific Chinese placeholders:

```text
[图X-X 请插入Multisim仿真截图]
[图X-X 请插入实验连接照片]
[图X-X 请插入电路原理图]
```

Style placeholders like image captions: centered, small font, grey text, and template-compatible spacing.

## Table Rules

- Derive `2^N` rows for `N` independent logic inputs.
- Use the row order extracted from the template. If the template has no row order, use ascending binary order from `0` to `2^N - 1`.
- Compute outputs only for supported logic functions.
- Format every chip truth table and chip function truth table as a three-line table: one top border, one header-bottom border, and one bottom border. Do not keep vertical borders or full-grid inner borders on chip truth tables.
- Keep system test records, hardware measurement records, fault tables, cover tables, and non-truth data tables in the template's table style unless the user explicitly requests otherwise.
- Preserve template borders, header style, alignment, and width behavior.
- Use percentage widths for WPS compatibility.
- When a reference sample contains both grouping mini-tables such as `输入/输出` and the main chip truth table, apply three-line formatting to the main chip truth table. Keep the grouping mini-table style only if the template or reference uses it as a visual label row.

## Postcheck Rules

Run `scripts/report_postcheck.py <docx> --truth-table-indexes <indexes>` after generation. Pass the zero-based indexes of all chip truth tables and chip function truth tables. The check must pass before delivery, except warnings for `【请填入实测值】` are acceptable when the user has not provided measured data.

Also audit that every `图X-X` and `表X-X` reference in nearby paragraphs points to an existing unique caption.
