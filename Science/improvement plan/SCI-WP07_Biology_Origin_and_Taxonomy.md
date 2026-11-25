---
type: work-package
id: SCI-WP07
title: "Biology: Origin of Life and Dichotomous Keys"
status: audited
priority: P3
closes: [F9, F15, F11]
depends: none
owner: "edu-agent/WP07"
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP07: Biology: Origin of Life and Dichotomous Keys

> **Goal:** extend the ม.6 diversity note with the two missing topics and fix its year label.
> **Closes:** F9 🟡, F15 for this note · **Priority:** P3 · **Depends on:** none · **Size:** 1 edit
> **Read first:** [[01_Science_Authoring_Spec]] · [[09_Diversity_of_Life]] · [[08_Evolution]] · [[10_Microbiology]]

---

## 1 | Why

0 hits for origin of life or dichotomous keys (F9). The note is also labelled ว322 (ม.5) while the official placement is ม.6 (F15).

## 2 | Scope

| File | Action |
|---|---|
| `Science/Advance/Biology/09_Diversity_of_Life.md` | **Edit** |

## 3 | Official Outcomes (the whole ม.6 part of the cell)

| Code | Official learning outcome (ผลการเรียนรู้) |
|---|---|
| `ชีววิทยา ม.6 G2/1` | อภิปรายความสำคัญของความหลากหลายทางชีวภาพ และความเชื่อมโยงระหว่างความหลากหลายทางพันธุกรรม ความหลากหลายของสปีชีส์ และความหลากหลายของระบบนิเวศ |
| `ชีววิทยา ม.6 G2/2` | อธิบายการเกิดเซลล์เริ่มแรกของสิ่งมีชีวิตและวิวัฒนาการของสิ่งมีชีวิตเซลล์เดียว |
| `ชีววิทยา ม.6 G2/3` | อธิบายลักษณะสำคัญ และยกตัวอย่างสิ่งมีชีวิตกลุ่มแบคทีเรีย สิ่งมีชีวิตกลุ่มโพรทิสต์ สิ่งมีชีวิตกลุ่มพืช สิ่งมีชีวิตกลุ่มฟังไจ และสิ่งมีชีวิตกลุ่มสัตว์ |
| `ชีววิทยา ม.6 G2/4` | อธิบาย และยกตัวอย่างการจำแนกสิ่งมีชีวิตจากหมวดหมู่ใหญ่จนถึงหมวดหมู่ย่อย และวิธีการเขียนชื่อวิทยาศาสตร์ในลำดับขั้นสปีชีส์ |
| `ชีววิทยา ม.6 G2/5` | สร้างไดโคโทมัสคีย์ในการระบุสิ่งมีชีวิตหรือตัวอย่างที่กำหนดออกเป็นหมวดหมู่ |

## 4 | Tasks

1. **Frontmatter:** replace `course_codes` and add the plan fields, plus `updated:`.

```yaml
standards: []
outcomes: ["ชีววิทยา ม.6 G2"]
course_codes: ["ว323"]
```

2. **Section 1 Course Coverage:** a single `### ม.6 (ว323)` heading; remove other year headings.
3. **Add a section "Origin of the First Cells":** early Earth conditions, the Miller–Urey experiment, RNA world (as a hypothesis), protocells, prokaryotes to eukaryotes by endosymbiosis (outcome 2).
4. **Add a section "Building a Dichotomous Key":** rules for paired statements, a worked key of 6–8 organisms as a table or mermaid flowchart (outcome 5).
5. **Check** that outcomes 1, 3 and 4 (biodiversity levels, the major groups, ranks and scientific names) are present; patch if thin.

- [x] **origin of the first cells**: at least 1 match(es) of `เซลล์เริ่มแรก|first cell|origin of life`
- [x] **Miller-Urey experiment**: at least 1 match(es) of `Miller|มิลเลอร์`
- [x] **endosymbiosis**: at least 1 match(es) of `endosymbio|เอนโดซิมไบโอซิส`
- [x] **dichotomous key**: at least 2 match(es) of `ไดโคโทมัสคีย์|dichotomous key`
- [x] **scientific names**: at least 1 match(es) of `ชื่อวิทยาศาสตร์|binomial|scientific name`

## 5 | Acceptance Criteria

- [x] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP07` → PASS
- [x] Global gates G1–G8 met; scientific names in italics with correct binomial format

## 6 | Hand-offs Expected

- none (SCI-WP13 checks the baseline still maps this note)

---

## 7 | Completion Report

- **Owner:** edu-agent/WP07
- **Date:** 2026-11-25
- **Files created:** none
- **Files edited:** `Science/Advance/Biology/09_Diversity_of_Life.md`
- **Checker:** `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP07` → `=== SCI-WP07: PASS (8 pass, 0 warn, 0 fail)`, exit 0
- **Mermaid parsed:** yes: both `flowchart TD` blocks parsed with mermaid 12.3.0 under jsdom
- **Hand-offs:** none. SCI-WP13 should confirm the baseline still maps `09_Diversity_of_Life` to `ชีววิทยา ม.6 G2`.
- **Open questions:** The note is about 23 KB, above the 7–14 KB new-note band, because one note now homes all five G2 outcomes and two new topics. Section 1 keeps a single Semester 1 row, matching the old note's single-semester label; if the school splits the outcomes across two semesters, that row can be re-split without touching the content sections.

## 8 | Audit Notes

**Audited 2026-11-25.** Checker PASS, 0 fail; gates G1-G8 verified. See [[knowledge_audit_20261125_science-standards-reaudit]] for the closure table and per-package verdict.
