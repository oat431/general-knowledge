---
type: work-package
id: MATH-WP05
title: "Realign algebra, geometry and measurement (Fundamental 10–16)"
status: ready
priority: P1
closes: [F1,F2,F6,F8]
depends: none
owner: ""
created: 2026-11-26
tags: [improvement-plan, mathematics, work-package]
---

# MATH-WP05: Realign algebra, geometry and measurement (Fundamental 10–16)

> **Goal:** put every topic in the seven algebra, geometry and measurement notes (10–16) into the grade where the official 2560 indicators place it, cite the indicator codes, and patch the thin topics.
> **Closes:** F6 🔴 (grade placement) for these notes, F8 (traceability), part of F1 and F2 (patches in 11 and 12) · **Priority:** P1 · **Depends on:** none · **Size:** 7 note edits
> **Read first:** [[01_Mathematics_Authoring_Spec]] §2 (section 1 rules) · [[00_Mathematics_Improvement_Plan]] · audit §8.1 in [[knowledge_audit_20261126_math-standards]]

---

## 1 | Why

The audit found at least 10 of the 20 Fundamental notes placing a topic in a grade the official indicators contradict (F6): sets at ม.1 instead of ม.4, probability from ป.4 instead of ม.3, negative numbers at ป.5 instead of ม.1. A parent following the note would talk about the wrong topic for the child's year. Rebuilding section 1 from the official indicators fixes this and makes every note traceable.

## 2 | Scope (files you own)

{{FUND_TABLE:MATH-WP05}}

All are existing notes: **edit, do not recreate**. Keep sections 2 onward unless a grade mention there is now wrong or the note's guidance below says otherwise.

## 3 | Method (per note)

1. Read the note's indicator table and the core-content callouts below (official Thai text).
2. Rewrite **"## 1 | Grade Band Breakdown"** in the new format ([[01_Mathematics_Authoring_Spec]] §2): one row per grade that has indicators, with the code range in the **Indicators** column and the row's first cell set to that grade (`| **ป.6** |`). Scope and Key Skills come from what the indicators ask for. Bands with no indicators get the one-line "_No indicators…_" note.
3. Search sections 3+ for grade mentions (`ป.`, `ม.`) and fix any that contradict the table.
4. Content the indicators do **not** ask for may stay in sections 3+, labelled "(enrichment)"; it must not appear as a grade row in section 1.
5. Add the frontmatter fields (`standards`, `updated`); fix `course_codes` to the grades that now have indicators (ค111–ค116 = ป.1–ป.6, ค211–ค213 = ม.1–ม.3; keep the existing value for support notes).
6. Apply the note-specific guidance and content rules.
7. Run `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP05`.

---

## 4 | [[10_Patterns_and_Algebraic_Thinking]]

{{FM:10_Patterns_and_Algebraic_Thinking}}

{{IND:10_Patterns_and_Algebraic_Thinking}}

**Content rules:**

{{RULES:10_Patterns_and_Algebraic_Thinking}}

---

## 5 | [[11_Basic_Algebra]]

{{FM:11_Basic_Algebra}}

{{IND:11_Basic_Algebra}}

**Guidance:** Add a section **Linear Inequalities in One Variable (ม.3)**: properties of inequality (สมบัติของการไม่เท่ากัน), flipping the sign when multiplying by a negative, solving, showing solutions on a number line, and word problems (`ค1.3 ม.3/1`). Move any inequality content now shown at ม.2 to ม.3. Quadratic equations and systems now have their own notes (`23_Quadratic_Equations_and_Functions`, `24_Systems_of_Linear_Equations`): shorten those parts to a summary that points there.

**Content rules:**

{{RULES:11_Basic_Algebra}}

---

## 6 | [[12_Geometry_Shapes]]

{{FM:12_Geometry_Shapes}}

{{IND:12_Geometry_Shapes}}

**Guidance:** Add a section **2D and 3D Relationships (ม.1)**: cross-sections (หน้าตัด) of prisms, cylinders, cones and spheres, and front, side and top views (ภาพด้านหน้า ด้านข้าง ด้านบน) of solids built from cubes (`ค2.2 ม.1/2`). Keep parallel lines, congruence and Pythagoras, now in the ม.2 row. Constructions with compass and straightedge, transformations, similarity and circles now have their own notes (26–29): point there.

**Content rules:**

{{RULES:12_Geometry_Shapes}}

---

## 7 | [[13_Measurement]]

{{FM:13_Measurement}}

{{IND:13_Measurement}}

**Guidance:** Telling time, duration and money problems now live in `25_Time_and_Money`: keep a short summary and point there.

**Content rules:**

{{RULES:13_Measurement}}

---

## 8 | [[14_Area_and_Perimeter]]

{{FM:14_Area_and_Perimeter}}

{{IND:14_Area_and_Perimeter}}

**Guidance:** Area starts at **ป.4** with rectangles (`ค2.1 ป.4/3`); ป.5 parallelograms and rhombuses (`ค2.1 ป.5/4`); ป.6 polygons and circles (`ค2.1 ป.6/2-3`). No indicators at ม.1–ม.3: label sectors and later material enrichment.

**Content rules:**

{{RULES:14_Area_and_Perimeter}}

---

## 9 | [[15_Volume_and_Surface_Area]]

{{FM:15_Volume_and_Surface_Area}}

{{IND:15_Volume_and_Surface_Area}}

**Guidance:** ป.5 rectangular prisms (`ค2.1 ป.5/3`), ป.6 solids made of rectangular prisms (`ค2.1 ป.6/1`), **ม.2** prisms and cylinders (`ค2.1 ม.2/1-2`), **ม.3** pyramids, cones and spheres (`ค2.1 ม.3/1-2`).

**Content rules:**

{{RULES:15_Volume_and_Surface_Area}}

---

## 10 | [[16_Coordinate_Plane]]

{{FM:16_Coordinate_Plane}}

{{IND:16_Coordinate_Plane}}

**Content rules:**

{{RULES:16_Coordinate_Plane}}

---

## 11 | Official Core Content for These Notes

The official core-content lists (สาระการเรียนรู้แกนกลาง) for every grade cell homed in this WP, once each. A cell's list covers the whole standard at that grade, so it may include topics owned by other notes.

{{CONTENT_WP:MATH-WP05}}

---

## 12 | Acceptance Criteria

- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP05` → PASS (the checker fails any code placed in another grade's row)
- [ ] Global gates G1–G8 met; the auditor spot-checks every note's section 1 against the indicator tables above
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## 13 | Hand-offs Expected

- none for the baseline (MATH-WP08 updates the map after the new notes exist); list any cross-links you want added to notes you do not own

---

## 14 | Completion Report

_(Implementer fills this in. Format: [[01_Mathematics_Authoring_Spec]] §8.)_

## 15 | Audit Notes

_(Auditor only.)_
