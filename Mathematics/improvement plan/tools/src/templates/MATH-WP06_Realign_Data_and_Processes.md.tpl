---
type: work-package
id: MATH-WP06
title: "Realign data, chance and processes (Fundamental 17–20)"
status: ready
priority: P1
closes: [F5,F6,F8]
depends: none
owner: ""
created: 2026-11-26
tags: [improvement-plan, mathematics, work-package]
---

# MATH-WP06: Realign data, chance and processes (Fundamental 17–20)

> **Goal:** put every topic in the four data, chance and process notes (17–20) into the grade where the official 2560 indicators place it, cite the indicator codes, and patch the thin topics.
> **Closes:** F6 🔴 (grade placement) for these notes, F8 (traceability), F5 (data displays) · **Priority:** P1 · **Depends on:** none · **Size:** 4 note edits
> **Read first:** [[01_Mathematics_Authoring_Spec]] §2 (section 1 rules) · [[00_Mathematics_Improvement_Plan]] · audit §8.1 in [[knowledge_audit_20261126_math-standards]]

---

## 1 | Why

The audit found at least 10 of the 20 Fundamental notes placing a topic in a grade the official indicators contradict (F6): sets at ม.1 instead of ม.4, probability from ป.4 instead of ม.3, negative numbers at ป.5 instead of ม.1. A parent following the note would talk about the wrong topic for the child's year. Rebuilding section 1 from the official indicators fixes this and makes every note traceable.

## 2 | Scope (files you own)

{{FUND_TABLE:MATH-WP06}}

All are existing notes: **edit, do not recreate**. Keep sections 2 onward unless a grade mention there is now wrong or the note's guidance below says otherwise.

## 3 | Method (per note)

1. Read the note's indicator table and the core-content callouts below (official Thai text).
2. Rewrite **"## 1 | Grade Band Breakdown"** in the new format ([[01_Mathematics_Authoring_Spec]] §2): one row per grade that has indicators, with the code range in the **Indicators** column and the row's first cell set to that grade (`| **ป.6** |`). Scope and Key Skills come from what the indicators ask for. Bands with no indicators get the one-line "_No indicators…_" note.
3. Search sections 3+ for grade mentions (`ป.`, `ม.`) and fix any that contradict the table.
4. Content the indicators do **not** ask for may stay in sections 3+, labelled "(enrichment)"; it must not appear as a grade row in section 1.
5. Add the frontmatter fields (`standards`, `updated`); fix `course_codes` to the grades that now have indicators (ค111–ค116 = ป.1–ป.6, ค211–ค213 = ม.1–ม.3; keep the existing value for support notes).
6. Apply the note-specific guidance and content rules.
7. Run `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP06`.

---

## 4 | [[17_Sets]]

{{FM:17_Sets}}

{{IND:17_Sets}}

**Guidance:** Sets have **no Fundamental indicator**: the official start is ม.4 (`ค1.1 ม.4/1`, home [[01_Sets_and_Logic]]). Rebuild section 1 so every band says so, and present the note as an early-start enrichment note for curious ม.1–ม.3 students.

**Content rules:**

{{RULES:17_Sets}}

---

## 5 | [[18_Statistics_Data_Handling]]

{{FM:18_Statistics_Data_Handling}}

{{IND:18_Statistics_Data_Handling}}

**Guidance:** Add **dot plots, stem-and-leaf plots and histograms with measures of centre (ม.2)** and **box plots with quartiles (ม.3)** (`ค3.1 ม.2/1`, `ค3.1 ม.3/1`), each with a small worked data set. Correct the primary rows: pictographs ป.1–ป.3, one-way tables ป.3, bar graphs and two-way tables ป.4 (read) and ป.5 (draw), line graphs ป.5, pie charts ป.6.

**Content rules:**

{{RULES:18_Statistics_Data_Handling}}

---

## 6 | [[19_Probability]]

{{FM:19_Probability}}

{{IND:19_Probability}}

**Guidance:** Section 1 must show **ม.3 only** (`ค3.2 ม.3/1`: random experiments and the probability of an event). Chance vocabulary and simple experiments now shown at ป.4–ม.2 stay as "(enrichment)". Conditional probability is not in the core: label it enrichment and point to [[17_Probability]] (ม.4–ม.5).

**Content rules:**

{{RULES:19_Probability}}

---

## 7 | [[20_Mathematical_Processes]]

{{FM:20_Mathematical_Processes}}

{{IND:20_Mathematical_Processes}}

**Guidance:** This is a **support note** for the five mathematical skills and processes (ทักษะและกระบวนการทางคณิตศาสตร์: problem solving, communication, connections, reasoning, creative thinking), which have no indicators. Keep `standards: []`; make section 1 a grade-band summary that does not contradict other notes, and name the five official skills with their Thai names.

**Content rules:**

{{RULES:20_Mathematical_Processes}}

---

## 8 | Official Core Content for These Notes

The official core-content lists (สาระการเรียนรู้แกนกลาง) for every grade cell homed in this WP, once each. A cell's list covers the whole standard at that grade, so it may include topics owned by other notes.

{{CONTENT_WP:MATH-WP06}}

---

## 9 | Acceptance Criteria

- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP06` → PASS (the checker fails any code placed in another grade's row)
- [ ] Global gates G1–G8 met; the auditor spot-checks every note's section 1 against the indicator tables above
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## 10 | Hand-offs Expected

- none for the baseline (MATH-WP08 updates the map after the new notes exist); list any cross-links you want added to notes you do not own

---

## 11 | Completion Report

_(Implementer fills this in. Format: [[01_Mathematics_Authoring_Spec]] §8.)_

## 12 | Audit Notes

_(Auditor only.)_
