---
type: work-package
id: SCI-WP07
title: "Biology: Origin of Life and Dichotomous Keys"
status: ready
priority: P3
closes: [F9, F15, F11]
depends: none
owner: ""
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

{{OUT:ชีววิทยา ม.6 G2}}

## 4 | Tasks

1. **Frontmatter:** replace `course_codes` and add the plan fields, plus `updated:`.

{{FM:09_Diversity_of_Life}}

2. **Section 1 Course Coverage:** a single `### ม.6 (ว323)` heading; remove other year headings.
3. **Add a section "Origin of the First Cells":** early Earth conditions, the Miller–Urey experiment, RNA world (as a hypothesis), protocells, prokaryotes to eukaryotes by endosymbiosis (outcome 2).
4. **Add a section "Building a Dichotomous Key":** rules for paired statements, a worked key of 6–8 organisms as a table or mermaid flowchart (outcome 5).
5. **Check** that outcomes 1, 3 and 4 (biodiversity levels, the major groups, ranks and scientific names) are present; patch if thin.

{{RULES:09_Diversity_of_Life}}

## 5 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP07` → PASS
- [ ] Global gates G1–G8 met; scientific names in italics with correct binomial format

## 6 | Hand-offs Expected

- none (SCI-WP13 checks the baseline still maps this note)

---

## 7 | Completion Report

_(Implementer fills this in.)_

## 8 | Audit Notes

_(Auditor only.)_
