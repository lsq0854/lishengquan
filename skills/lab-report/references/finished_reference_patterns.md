# Finished Reference Patterns

Use this file when the user provides a completed lab report as a reference sample. The reference sample is used for layout, numbering, section order, wording rhythm, and domain-specific report conventions. It is not a source for personal information, measured data, screenshots, or physical photos unless the user explicitly says those exact values should be reused.

## Reference Ingestion Rules

- Extract the finished report's cover structure, body container structure, section heading styles, paragraph spacing, image-caption style, table-caption style, and table border style before generating or revising a report.
- Preserve the reference's report-facing terminology when it is part of the course convention, including pin labels and short aliases used in the report. If the reference uses labels that differ from the datasheet database, keep the reference labels in the report text and keep datasheet labels in source notes or chip database fields. If the conflict affects a circuit connection, ask the user for the exact course-required label set.
- Do not copy student name, student ID, class, date, location, instructor, observed values, simulation images, hardware photos, or signatures from a finished reference unless the user explicitly provides them as the target report's data.
- If the finished reference contains duplicated figure/table numbers or stale internal references, use its numbering pattern but regenerate a non-duplicated sequence for the new report.
- If a paragraph says "如表X所示" and the following caption uses a different table number, rewrite the paragraph reference to match the generated caption.

## Experiment 7 Countdown Reference

Source reference inspected: a local completed Experiment 7 rocket-countdown report sample.

Reusable layout and structure:

- Main title: `实验报告七`.
- Cover table fields: `实验名称`, `学生姓名`, `学 号`, `专业班级`, `实验时间`, `实验地点`, `指导教师`, `评定成绩`.
- Body is placed inside the large cover table's report-content row.
- Major sections use `一、实验目的`, `二、实验设备`, `三、实验原理`, `四、实验内容`, `五、实验结果分析`, `六、实验总结`.
- The finished reference leaves `六、实验总结` as a heading area; treat this as a handwritten or student-filled area when the template does not require typed summary text.

Reusable experiment purpose and equipment pattern:

- Purpose item 1 combines safety and professional discipline: `熟悉实验操作流程，强化安全实验、严谨操作的职业素养`.
- Purpose items should cover core chip principles, Multisim simulation, hardware wiring/debugging, fault analysis, and engineering awareness.
- Equipment list for the 10 s countdown system includes `数字电子技术实验台`, `数字万用表`, `74LS192×2`, `CD4511×1`, `74LS04×1`, `共阴极数码管×1`, `有源蜂鸣器×1`, `NPN三极管×1`, `按键×2`, `1Hz脉冲信号源`, `面包板`, `导线`, `限流电阻220Ω`, and `Multisim14.0软件`.

Reusable system principle pattern:

- Overall function: `74LS192十进制可逆计数器 + CD4511 + 共阴数码管 + 蜂鸣器 + 启停按键 + 复位按键` implements a 10 s countdown.
- Timing rule: a 1 Hz pulse drives the 74LS192 down-count clock so the display changes once per second.
- Display rule: `Q3~Q0` output BCD code is sent to `CD4511`, and `a~g` drive the common-cathode display.
- Alarm rule: the 74LS192 borrow output `BO` is used for terminal alarm logic.
- Reset rule: the reset key clears the counter and stops the countdown state.

## Numbering Rules From The Finished Reference

Use hierarchical numbering for Experiment 7:

- Chip-test subsection captions use `表7-1-n` and `图7-1-n`.
- System-design subsection captions use `表7-2-n` and `图7-2-n`.
- 74LS192 chip-test sequence:
  - `表7-1-1  74LS192逻辑真值表`
  - `图7-1-1  74LS192逻辑仿真图`
  - `表7-1-2  74LS192逻辑真值表`
  - `图7-1-2 74LS192实验连接图`
  - `表7-1-3 测试74LS192实验真值表`
- CD4511 chip-test sequence:
  - `表7-1-4  CD4511逻辑真值表`
  - `图7-1-3  CD4511逻辑仿真图`
  - `表7-1-5  CD4511逻辑真值表`
  - `图7-1-4 CD4511实验连接图`
  - The next CD4511 experiment table must continue as `表7-1-6`, because the finished reference repeats `表7-1-5`.
- System-design sequence:
  - `图7-2-1 整体系统逻辑框图`
  - `图7-2-2 电路原理图`
  - `图7-2-3 整体系统仿真图`
  - `表7-2-1仿真数据记录表`
  - `图7-2-4 硬件实物图`
  - `表7-2-2硬件实测记录表`

## Chip-Test Content Pattern

For each tested chip, use this order:

1. `理论计算`: introduce input/output symbols, state the chip function, then provide the chip function truth table.
2. `Multisim仿真验证`: list Multisim 14 setup steps, chip and component selection, wiring rule, input-state changes, and result recording.
3. `实验验证`: list physical insertion, VCC/GND wiring, input/output connection, state-by-state testing, comparison with theory/simulation, and fault checking.

For 74LS192 in this course-style report:

- Report-facing control labels may include `CLR`, `LD`, `CPU`, `CPD`, `D3~D0`, `Q3~Q0`, and `BO`.
- The function rows include asynchronous clear, asynchronous load, count up, count down, and hold/no-change states.
- When using the verified chip database, map datasheet labels to the report-facing labels only when the template or reference establishes that alias.

For CD4511 in this course-style report:

- Report-facing inputs include `LE`, `D`, `C`, `B`, `A`, and output segments `a~g`.
- Course wording can use `LI、BI接 5V，LE 接地，D/C/B/A 接电平开关，a~g 经电阻接数码管`; preserve this wording when it is extracted from the reference or template.
- The CD4511 truth table must include lamp-test, blanking, BCD 0-9 display rows, and blank rows for invalid BCD codes when supported by the chip database.

## System-Design Content Pattern

For the countdown system section, include:

- `方案设计与理论逻辑推导`.
- Logic parameter: `倒计时初始值N=10`.
- Preset logic: 74LS192 parallel input value `1010` is loaded by the course-required preset control.
- Count control: `CPU接VCC`, 1 Hz clock connects to `CPD`.
- Alarm logic: `BO（借位）` drives the buzzer path through the transistor or inversion/drive stage required by the circuit.
- Reset logic: reset key clears the counter and terminates the countdown.
- Simulation implementation steps: create the Multisim project, place 74LS192, CD4511, 74LS04, common-cathode display, pulse source, switches, resistors, transistor, buzzer, VCC/GND, then wire and test.
- Hardware implementation steps: align chip notch, connect VCC/GND, wire pulse, preset/count pins, CD4511 decoder, display resistors, buzzer driver, reset/start keys, then check for open circuits and short circuits.

System test tables should use the same row set only when those states are part of the user's requirements:

- `待机未启动`
- `启动瞬间`
- `倒计时中（5s）` or `倒计时中间值`
- `倒计时终点 0` or `计数到 0`
- `倒计时中途按下复位` or `中途复位`

If the user has not provided observed data, fill the observation and conclusion cells with `【请填入实测值】` instead of copying the finished reference's `正确`, `无声`, or displayed values.

## Analysis Pattern

For Experiment 7-style system reports, write the result analysis in five paragraphs:

1. `功能完整性分析`: compare theory, Multisim, and hardware; cover preset, down-count, BCD display, terminal alarm, and reset.
2. `时序逻辑分析`: discuss 1 Hz clock edge behavior, CPD triggering, CPU fixed level, preset/reset inactive states, BO terminal behavior, and jump-count risks.
3. `故障与误差分析`: cover CD4511 input/segment wiring, common-cathode grounding, current-limiting resistors, CPD pulse input, CPU level, preset/reset level, VCC/GND, BO path, 74LS04 inversion, transistor polarity, buzzer polarity, key pull-up/pull-down, debounce, and decoupling capacitor.
4. `工程应用与改进分析`: discuss real engineering needs such as clock precision, redundancy, electromagnetic compatibility, self-test, safety interlock, debounced keys, latch display, terminal count stop, and audible/visual alarm.
5. `综合结论`: state whether the 10 s countdown, display, alarm, simulation consistency, and physical debugging meet the experiment objective; identify clock, key, wiring, and floating-control issues as engineering error sources.

Do not generate identical analysis text for every report. Reuse this paragraph structure and technical coverage, but vary sentence order and phrasing.
