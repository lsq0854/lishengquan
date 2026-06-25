# Lightweight Course Lab Reports

Use this reference for programming, data-structure, algorithm, computer-science, and general course lab reports where the user provides:

- one `.docx` report template;
- one `.docx` experiment guide;
- a request such as "按模板完成实验三/四", "重复上次操作", or "依据指导书生成实验报告".

## Core Strategy

Use a template-preserving workflow:

1. Parse the template first.
2. Locate the exact report block for the requested experiment.
3. Preserve the template block's outer structure, field rows, merged cells, page setup, and scoring region.
4. Replace only the report body/content cell unless the user explicitly asks to edit cover metadata.
5. Fill content from the experiment guide, not from memory.
6. Leave unknown screenshots, measured outputs, personal reflections, and run logs as explicit placeholders.

This mode is the default for data-structure and programming reports because schools often grade the template format more strictly than the generated prose.

## Template Block Detection

Read the template with `python-docx` and, when needed, with OOXML text extraction.

Prefer exact anchors:

- table row or cell containing `实验名称`;
- experiment title cell, such as `二叉树的基本操作`;
- report heading text, such as `实验报告三`;
- scoring row or cell containing `评定成绩`;
- body prompt cell containing chapter names such as `一、实验目的`, `四、实验内容及步骤`, `五、实验结果记录`.

When `python-docx` cannot read text inside floating shapes or wrapped content, use recognized table indexes only after printing the table text and verifying the exact experiment title in that table.

If no exact title or table anchor is found, ask the user to identify the requested template block.

## Body Replacement Rules

For a table-style report block:

- Keep the report heading, metadata rows, merged cells, borders, and `评定成绩` row.
- Replace the large body cell content only.
- Preserve existing chapter names and order when the template already lists them.
- If the template says the心得 is handwritten, output only the heading/prompt and blank lines.
- If the template requires "运行结果截图", use a specific placeholder such as `[图4-4 请插入查找算法程序运行结果截图]`.

Do not modify:

- student name, student ID, class, date, location, or teacher unless the user provides replacements;
- cover page fields;
- grading/scoring cells;
- handwritten-only regions.

## Guide Extraction

Extract exact information from the guide:

- experiment title;
- experiment purpose;
- required devices/software;
- background principles;
- tasks and steps;
- function names, variable names, array values, test inputs, and expected outputs;
- report requirements and thinking questions.

For code:

- preserve exact identifiers from the guide;
- remove source placeholders such as `TODO` or `请在此处补全代码` in the final report;
- write complete code only when the guide provides enough algorithm detail;
- if a required implementation detail is absent, ask the user instead of inventing it.

For tables:

- use guide-provided test sequences and expected values;
- use `【请填入实测值】` for actual run results not present in the guide;
- use three-line formatting for report data tables unless the template explicitly uses full-grid tables for that role.

## Content Pattern

Use this section order when the template permits it:

1. `一、实验目的`
2. `二、实验设备`
3. `三、实验原理`
4. `四、实验内容及步骤`
5. `五、实验结果记录`
6. `六、实验思考`
7. `实验心得` or the exact template wording

For programming and algorithm reports, include:

- concise principle paragraphs;
- algorithm design explanation;
- specific flowchart/image placeholders;
- core code blocks;
- test result tables;
- result analysis paragraphs tied to the table captions;
- thinking-question answers based on the guide.

## Data Integrity

Never fabricate:

- screenshots;
- compiled/run output not present in files;
- measured values;
- personal handwritten心得;
- student metadata.

Allowed guide-derived values:

- expected outputs printed in the guide;
- theoretical ASL, complexity, traversal sequence, or other deterministic results stated in the guide;
- deterministic results computed directly from guide-provided algorithms and data.

When deterministic computation is not trivial or not source-backed, ask the user or keep a placeholder.

## Output Naming

Name the output as:

```text
实验报告N_实验简称.docx
```

Use the exact experiment number and the shortest clear title extracted from the template or guide.

## Verification

After generation:

1. Run `scripts/report_postcheck.py`.
2. Treat `【请填入实测值】` warnings as acceptable only when the user did not provide real measurements or screenshots.
3. Run the documents skill render workflow when `soffice` is available.
4. If rendering is unavailable because LibreOffice is missing, state that visual QA was not completed.
5. Inspect the final DOCX text through OOXML if Chinese paths or console encoding interfere with `python-docx`.
