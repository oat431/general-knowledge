---
type: work-package
id: SCI-WP01
title: "Computing Science for ป.1–ม.3"
status: ready
priority: P1
closes: [F1, F2, F11]
depends: none
owner: ""
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP01: Computing Science for ป.1–ม.3 (วิทยาการคำนวณ)

> **Goal:** give ว4.2 Computing Science a home in `Science/Fundamental/` for every grade from ป.1 to ม.3: three new notes, 40 indicators.
> **Closes:** F1 🔴 (ป.1–ป.6 has no note), F2 🟡 (ม.1–ม.3 only at ม.4+ depth), F11 for these notes · **Priority:** P1 · **Depends on:** none · **Size:** 3 new notes (7–14 KB each)
> **Read first:** [[01_Science_Authoring_Spec]] · [[00_Science_Improvement_Plan]]

---

## 1 | Why

ว4.2 is the only standard taught in all 12 grades, yet the vault has no note for ป.1–ม.3 (audit F1). The Advance notes in `Science/Advance/Computer Science/` are written for ม.4+; a parent of a ป.3 child cannot use them.

## 2 | Scope (files you own)

| File | Action | Indicators |
|---|---|---|
| `Science/Fundamental/23_Algorithms_and_Programming.md` | **Create** | 18: problem solving, algorithms, programming |
| `Science/Fundamental/24_Data_and_Information.md` | **Create** | 12: data, search, processing and presenting, computer systems |
| `Science/Fundamental/25_Digital_Safety_and_Media_Literacy.md` | **Create** | 10: safe and ethical ICT, credibility, misinformation, law |

Out of scope: the 12 Advance Computer Science notes (SCI-WP12 adds their metadata), any baseline file (SCI-WP13).

## 3 | Read First (existing notes to link and stay consistent with)

[[01_Computational_Thinking]] · [[04_Programming_Fundamentals]] · [[05_Functions_and_Modularity]] · [[06_Algorithms]] · [[02_Data_Representation]] · [[09_Computer_Systems_and_Networks]] · [[10_Databases]] · [[12_Digital_Citizenship]] · [[22_Technology_and_Engineering]] · [[01_Scientific_Method]] · [[12_Media_Literacy]] (Social Studies) · [[21_Digital_Citizenship]] (Career and Technology)

---

## 4 | Deliverable A: `23_Algorithms_and_Programming`

**Title:** `# Algorithms and Programming: อัลกอริทึมและการเขียนโปรแกรม`

**Frontmatter (copy exactly):**

{{FM:23_Algorithms_and_Programming}}

**Indicators homed here:**

{{IND:23_Algorithms_and_Programming}}

**Required sections (after the Fundamental template's sections 1–2):**

| # | Section | Must cover |
|---|---|---|
| 3 | Computational Thinking | decomposition, pattern recognition, abstraction (แนวคิดเชิงนามธรรม), algorithm design; a mermaid flowchart of the four ideas |
| 4 | From Trial and Error to Algorithms | ป.1 trial and error and comparison (ลองผิดลองถูก, การเปรียบเทียบ) → ป.1–ป.3 steps as pictures, symbols, text → ป.4–ป.6 logical reasoning (เหตุผลเชิงตรรกะ) → ม.1 abstraction → ม.2 computational thinking |
| 5 | Programming by Grade Band | unplugged and picture-block tools (ป.1–ป.3), Scratch with storyboard, conditions, variables, loops (ป.4–ป.6), text-based Python for math and science problems with logic and functions (ม.1–ม.2), an application integrated with another subject (ม.3) |
| 6 | Debugging | how to find and fix errors step by step (ตรวจหาข้อผิดพลาด), with one Scratch and one Python example |
| 7 | Worked Examples | at least one algorithm as a mermaid flowchart, one Scratch script described in words, one short Python snippet |
| 8 | Real-World Examples | Thai daily-life problems (route to school, OX game, ordering food) |
| 9 | Cross-Links | the Read First notes, plus the other two WP01 notes in backticks if you link them before they exist |

**Content rules:**

{{RULES:23_Algorithms_and_Programming}}

---

## 5 | Deliverable B: `24_Data_and_Information`

**Title:** `# Data and Information: ข้อมูลและสารสนเทศ`

{{FM:24_Data_and_Information}}

{{IND:24_Data_and_Information}}

| # | Section | Must cover |
|---|---|---|
| 3 | Data vs Information | ข้อมูล vs สารสนเทศ with examples; primary vs secondary data (ข้อมูลปฐมภูมิ, ข้อมูลทุติยภูมิ) |
| 4 | Creating, Storing and Finding Files | files, folders, naming, categorizing (ป.1–ป.2) |
| 5 | Searching the Internet | keywords, refining a search, comparing sources (ป.3–ป.6); link the credibility checks in note 25 |
| 6 | Processing and Presenting Data | collecting, organizing, spreadsheets, charts and infographics, choosing software by purpose (ป.3–ม.3) |
| 7 | Computer Systems and Communication | hardware, software, input-process-output, how networks and the internet move data (ม.2) |
| 8 | Data Projects (ม.3) | a full collect → process → evaluate → present cycle on a real topic |
| 9 | Real-World Examples, Cross-Links | |

{{RULES:24_Data_and_Information}}

---

## 6 | Deliverable C: `25_Digital_Safety_and_Media_Literacy`

**Title:** `# Digital Safety and Media Literacy: การใช้เทคโนโลยีสารสนเทศอย่างปลอดภัยและรู้เท่าทันสื่อ`

{{FM:25_Digital_Safety_and_Media_Literacy}}

{{IND:25_Digital_Safety_and_Media_Literacy}}

| # | Section | Must cover |
|---|---|---|
| 3 | Safe Use and Shared Agreements | classroom computer rules, device care, screen time (ป.1–ป.3) |
| 4 | Rights, Duties and Reporting | personal data, passwords, respecting others, cyberbullying, telling a trusted adult (แจ้งผู้เกี่ยวข้อง) (ป.4–ป.6) |
| 5 | Working Together Online | collaboration tools, netiquette (มารยาท), safe sharing (ป.5–ป.6) |
| 6 | Licences, Copyright and Creative Commons | terms of use (ม.1), publishing your own work with rights (ม.2), fair use of others' work (ม.3) |
| 7 | Thai Law | พระราชบัญญัติว่าด้วยการกระทำความผิดเกี่ยวกับคอมพิวเตอร์ (2007, amended 2017) and personal data protection (PDPA 2019) at a family level; no legal advice |
| 8 | Media Literacy | credibility checks (source, date, evidence, cross-checking), misinformation and its effects (ม.3/3), Thai fact-checking services |
| 9 | Real-World Examples, Cross-Links | |

{{RULES:25_Digital_Safety_and_Media_Literacy}}

---

## 7 | Official Core Content (สาระการเรียนรู้แกนกลาง) for ว4.2

The official content statements for each grade (they cover all three notes). Use them to decide depth and examples.

{{CONTENT:ว4.2:ป.1}}

{{CONTENT:ว4.2:ป.2}}

{{CONTENT:ว4.2:ป.3}}

{{CONTENT:ว4.2:ป.4}}

{{CONTENT:ว4.2:ป.5}}

{{CONTENT:ว4.2:ป.6}}

{{CONTENT:ว4.2:ม.1}}

{{CONTENT:ว4.2:ม.2}}

{{CONTENT:ว4.2:ม.3}}

---

## 8 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP01` → PASS
- [ ] Global gates G1–G8 in [[00_Science_Improvement_Plan]] met
- [ ] Each note's section 1 shows ป.1–3, ป.4–6, ม.1–3 bands with the cited ranges in the right grade rows
- [ ] Tools are named as examples ("for example Scratch, ScratchJr, Code.org"), not as the only correct choice

## 9 | Hand-offs Expected (for SCI-WP13)

- `Science - Overview`: ว4.2 ป.1–ม.3 rows → link the three new notes; reverse index rows for 23, 24, 25; 10-standards table ว4.2 home
- `00_Fundamental Science - Overview`: add the three notes as concept areas 23–25

---

## 10 | Completion Report

_(Implementer fills this in. Format: [[01_Science_Authoring_Spec]] §8.)_

## 11 | Audit Notes

_(Auditor only.)_
