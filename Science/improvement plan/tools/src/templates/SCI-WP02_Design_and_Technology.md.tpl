---
type: work-package
id: SCI-WP02
title: "Design and Technology (ม.1–ม.5)"
status: ready
priority: P1
closes: [F3, F4, F11]
depends: none
owner: ""
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP02: Design and Technology (การออกแบบและเทคโนโลยี, ม.1–ม.5)

> **Goal:** cover all 21 ว4.1 indicators: deepen the lower-secondary note and create the first upper-secondary note.
> **Closes:** F3 🔴 (ม.4–ม.5 has no note), F4 🟡 (ม.1–ม.3 thin), F11 for these notes · **Priority:** P1 · **Depends on:** none · **Size:** 1 major edit + 1 new note
> **Read first:** [[01_Science_Authoring_Spec]] · [[00_Science_Improvement_Plan]]

---

## 1 | Why

ว4.1 starts at ม.1 and has no primary indicators. Today [[22_Technology_and_Engineering]] mentions "engineering design" once and nothing on mechanisms-plus-electronics projects, sensors or microcontrollers; nothing covers ม.4–ม.5 (audit F3, F4).

## 2 | Scope (files you own)

| File | Action | Indicators |
|---|---|---|
| `Science/Fundamental/22_Technology_and_Engineering.md` | **Edit**: rebuild section 1, add sections | ว4.1 ม.1/1-5, ม.2/1-5, ม.3/1-5 |
| `Science/Advance/Design and Technology/01_Engineering_Design_and_Technology_Projects.md` | **Create** (new folder) | ว4.1 ม.4/1-5, ม.5/1 |

Out of scope: the new baseline overview `06_Design and Technology - Overview` (SCI-WP13 creates it).

## 3 | Read First

[[22_Technology_and_Engineering]] · [[01_Scientific_Method]] · [[14_Energy]] · [[18_Electricity_and_Magnetism]] · [[13_Forces_and_Motion]] · [[01_Computational_Thinking]]

---

## 4 | Deliverable A: edit `22_Technology_and_Engineering`

{{FM:22_Technology_and_Engineering}}

{{IND:22_Technology_and_Engineering}}

**Tasks**

1. **Rebuild section 1** in the new format. ป.1–3 and ป.4–6 bands: one line each, "_No ว4.1 indicators at primary level: technology here is taught through computing (ว4.2) and simple machines (ว2.3 ม.2)._" Keep the existing primary content in later sections, labelled "(enrichment)".
2. **Add or expand sections** (keep the existing sections; insert before Real-World Examples):

| Section | Must cover |
|---|---|
| Technology as a System | input, process, output, feedback (ตัวป้อน กระบวนการ ผลผลิต ข้อมูลย้อนกลับ); what drives technology change and trends (ม.1/1, ม.2/1, ม.3/1) |
| The Engineering Design Process | the 6 IPST steps (identify the problem, gather ideas, design, plan and build, test and improve, present) as a mermaid flowchart; how each step deepens from ม.1 to ม.3 |
| Mechanisms, Electricity and Electronics in Projects | levers, gears, pulleys, cams; simple circuits, switches, motors; sensors (เซนเซอร์); microcontroller boards (e.g. KidBright, micro:bit, Arduino) |
| Community and Local Problems | choosing a real problem in the community or local area (ม.2/2, ม.3/2), constraints and resources, intellectual property (ทรัพย์สินทางปัญญา) |
| Workshop Safety | tools, electricity, materials |

{{RULES:22_Technology_and_Engineering}}

---

## 5 | Deliverable B: create `01_Engineering_Design_and_Technology_Projects`

**Path:** `Science/Advance/Design and Technology/01_Engineering_Design_and_Technology_Projects.md` (create the folder)
**Title:** `# Engineering Design and Technology Projects: การออกแบบเชิงวิศวกรรมและโครงงานเทคโนโลยี`

Frontmatter: Advance template, but `course_codes: []` (the vault has no year label for this subject) and **no** `outcomes:` field.

{{FM:01_Engineering_Design_and_Technology_Projects}}

{{IND:01_Engineering_Design_and_Technology_Projects}}

| # | Section | Must cover |
|---|---|---|
| 1 | Course Coverage | `### ม.4` (5 indicators) and `### ม.5` (project) |
| 2 | Key Terminology | Thai–English table |
| 3 | Technology, Science and Mathematics | how technology relates to other disciplines; assessing impact on people, society, economy and environment (ม.4/1) |
| 4 | Complex Problems | defining problems with social impact, synthesizing methods, intellectual property (ม.4/2) |
| 5 | Designing with Software | CAD and design software, technical drawings, planning (ม.4/3) |
| 6 | Testing, Reasoning and Iteration | test plans, failure analysis, improvement and extension (ม.4/4) |
| 7 | Complex Technology | microcontrollers, sensors, IoT, 3D printing and laser cutting, safety (ม.4/5) |
| 8 | The Technology Project (ม.5) | project types, stages, documentation, presentation; one worked example project |
| 9 | Cross-Links | |

{{RULES:01_Engineering_Design_and_Technology_Projects}}

---

## 6 | Official Core Content for ว4.1

{{CONTENT:ว4.1:ม.1}}

{{CONTENT:ว4.1:ม.2}}

{{CONTENT:ว4.1:ม.3}}

{{CONTENT:ว4.1:ม.4}}

{{CONTENT:ว4.1:ม.5}}

---

## 7 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP02` → PASS
- [ ] Global gates G1–G8 met
- [ ] Note 22's existing primary-level material is kept (labelled enrichment), not deleted

## 8 | Hand-offs Expected (for SCI-WP13)

- Create `body-of-knowledge/Science/06_Design and Technology - Overview.md` and list it under the Science map's children
- `Science - Overview`: ว4.1 ม.4–ม.5 rows → link the new note; 10-standards table ว4.1 home

---

## 9 | Completion Report

_(Implementer fills this in.)_

## 10 | Audit Notes

_(Auditor only.)_
