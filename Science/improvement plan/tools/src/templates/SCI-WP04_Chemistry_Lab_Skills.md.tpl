---
type: work-package
id: SCI-WP04
title: "Chemistry: Lab Skills, Safety and Problem Solving"
status: ready
priority: P2
closes: [F6, F11]
depends: none
owner: ""
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP04: Chemistry: Lab Skills, Safety and Problem Solving (ทักษะและความปลอดภัยในปฏิบัติการเคมี)

> **Goal:** create the note for chemistry outcome group 3: lab practice and safety at ม.4, integrated problem solving at ม.6.
> **Closes:** F6 🟡 · **Priority:** P2 · **Depends on:** none · **Size:** 1 new note (8–14 KB)
> **Read first:** [[01_Science_Authoring_Spec]] · [[05_Stoichiometry]] and [[06_Solutions]] (they already cover outcomes 4–11 of the ม.4 cell)

---

## 1 | Why

The audit found 0 hits for lab safety, GHS or SDS across all notes (F6). In the 2560 curriculum, "ทักษะและความปลอดภัยในปฏิบัติการเคมี" is the first chapter of ม.4 chemistry, and ม.6 ends with an integrated problem-solving project.

## 2 | Scope

| File | Action |
|---|---|
| `Science/Advance/Chemistry/21_Lab_Skills_Safety_and_Problem_Solving.md` | **Create** |

## 3 | Official Outcomes to Cover

**ม.4 (this note owns 1–3; 4–11 live in 05 and 06, link to them):**

{{OUT:เคมี ม.4 G3}}

**ม.6 (this note owns all 4):**

{{OUT:เคมี ม.6 G3}}

## 4 | Deliverable

**Title:** `# Lab Skills, Safety and Problem Solving: ทักษะ ความปลอดภัย และการแก้ปัญหาทางเคมี`

{{FM:21_Lab_Skills_Safety_and_Problem_Solving}}

| # | Section | Must cover |
|---|---|---|
| 1 | Course Coverage | `### ม.4 (ว311)` and `### ม.6 (ว313)` |
| 2 | Key Terminology | Thai–English table |
| 3 | Lab Safety | rules and behaviour, personal protective equipment, GHS pictograms (table), Safety Data Sheets (SDS), storage, waste disposal, spills and first aid |
| 4 | Equipment and Measurement | glassware (beaker, cylinder, pipette, burette, volumetric flask), balances, reading a meniscus, significant figures and uncertainty |
| 5 | Planning and Reporting an Experiment | hypothesis, variables, procedure, data table, lab report structure (รายงานการทดลอง) |
| 6 | Quantitative Bridge | one-paragraph summary of units, mole and concentration with links to [[05_Stoichiometry]] and [[06_Solutions]] (do not duplicate them) |
| 7 | Integrated Problem Solving (ม.6) | defining a chemistry problem from daily life, work or industry; integrating science process skills or engineering design; presenting results; seminars and exhibitions |
| 8 | Common Problem Types | at least 3 worked problems (significant figures, dilution preparation, a safety-scenario decision) |
| 9 | Cross-Links | [[05_Stoichiometry]], [[06_Solutions]], [[20_Industrial_and_Applied_Chemistry]], [[01_Measurement_and_Scientific_Method]], [[01_Scientific_Method]] |

{{RULES:21_Lab_Skills_Safety_and_Problem_Solving}}

## 5 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP04` → PASS
- [ ] Global gates G1–G8 met; safety advice is conservative and matches standard school-lab practice

## 6 | Hand-offs Expected (for SCI-WP13)

- `02_Chemistry - Overview` and `Science - Overview` (Chemistry group 3): add this note

---

## 7 | Completion Report

_(Implementer fills this in.)_

## 8 | Audit Notes

_(Auditor only.)_
