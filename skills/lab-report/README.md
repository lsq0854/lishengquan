# Lab Report Skill

`lab-report` is a Codex skill for generating Chinese engineering course lab-report drafts from a school Word template and an experiment guide.

It is designed for data-structure, programming, algorithm, digital logic, analog electronics, physics, and general engineering labs. The skill preserves the school `.docx` template, fills the report body from source documents, and keeps unknown measured values or screenshots as explicit placeholders.

## What It Does

- Preserves Word/WPS report templates.
- Supports template-preserving course reports through Mode L.
- Extracts experiment purpose, principles, tasks, code, test data, and thinking questions from guides.
- Marks missing screenshots and measured results instead of fabricating them.
- Provides helper scripts for DOCX inspection, postcheck, truth tables, and table style checks.

## What It Does Not Do

- It does not invent measured values.
- It does not create fake screenshots.
- It does not fabricate compile logs, run logs, or personal handwritten reflections.
- It does not bypass course integrity requirements.

## Skill Layout

```text
lab-report/
  SKILL.md
  agents/
    openai.yaml
  references/
    report_patterns.md
    lightweight_reports.md
    finished_reference_patterns.md
    chip_knowledge_format.md
    datasheets/
      README.md
  scripts/
    chip_knowledge.json
    docx_report_inspect.py
    docx_table_style.py
    report_postcheck.py
    truth_table.py
```

## Install

Clone this repository into your Codex skills directory:

```powershell
git clone https://github.com/YOUR_NAME/lab-report-skill.git "$env:USERPROFILE\.codex\skills\lab-report"
```

Restart Codex, then invoke:

```text
$lab-report
```

## Typical Use

Provide:

- a school `.docx` report template;
- an experiment guide, usually `.docx`, `.html`, or `.pdf`;
- the experiment number or title.

Example request:

```text
$lab-report 按模板完成实验三，报告中的必要性内容若模板中有，则不要改变其格式
```

## Notes About Datasheets

This repository does not include third-party PDF datasheets. Place locally downloaded source manuals under `references/datasheets/` only when you have the right to use them.

## License

MIT License. See `LICENSE`.
