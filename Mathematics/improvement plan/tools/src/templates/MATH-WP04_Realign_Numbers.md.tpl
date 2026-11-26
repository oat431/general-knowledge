---
type: work-package
id: MATH-WP04
title: "Realign numbers and operations (Fundamental 01–09)"
status: ready
priority: P1
closes: [F6,F8]
depends: none
owner: ""
created: 2026-11-26
tags: [improvement-plan, mathematics, work-package]
---

# MATH-WP04: Realign numbers and operations (Fundamental 01–09)

> **Goal:** put every topic in the nine number and operations notes (01–09) into the grade where the official 2560 indicators place it, cite the indicator codes, and patch the thin topics.
> **Closes:** F6 🔴 (grade placement) for these notes, F8 (traceability) · **Priority:** P1 · **Depends on:** none · **Size:** 9 note edits
> **Read first:** [[01_Mathematics_Authoring_Spec]] §2 (section 1 rules) · [[00_Mathematics_Improvement_Plan]] · audit §8.1 in [[knowledge_audit_20261126_math-standards]]

---

## 1 | Why

The audit found at least 10 of the 20 Fundamental notes placing a topic in a grade the official indicators contradict (F6): sets at ม.1 instead of ม.4, probability from ป.4 instead of ม.3, negative numbers at ป.5 instead of ม.1. A parent following the note would talk about the wrong topic for the child's year. Rebuilding section 1 from the official indicators fixes this and makes every note traceable.

## 2 | Scope (files you own)

{{FUND_TABLE:MATH-WP04}}

All are existing notes: **edit, do not recreate**. Keep sections 2 onward unless a grade mention there is now wrong or the note's guidance below says otherwise.

## 3 | Method (per note)

1. Read the note's indicator table and the core-content callouts below (official Thai text).
2. Rewrite **"## 1 | Grade Band Breakdown"** in the new format ([[01_Mathematics_Authoring_Spec]] §2): one row per grade that has indicators, with the code range in the **Indicators** column and the row's first cell set to that grade (`| **ป.6** |`). Scope and Key Skills come from what the indicators ask for. Bands with no indicators get the one-line "_No indicators…_" note.
3. Search sections 3+ for grade mentions (`ป.`, `ม.`) and fix any that contradict the table.
4. Content the indicators do **not** ask for may stay in sections 3+, labelled "(enrichment)"; it must not appear as a grade row in section 1.
5. Add the frontmatter fields (`standards`, `updated`); fix `course_codes` to the grades that now have indicators (ค111–ค116 = ป.1–ป.6, ค211–ค213 = ม.1–ม.3; keep the existing value for support notes).
6. Apply the note-specific guidance and content rules.
7. Run `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP04`.

---

## 4 | [[01_Numbers_and_Numeration]]

{{FM:01_Numbers_and_Numeration}}

{{IND:01_Numbers_and_Numeration}}

**Guidance:** Number ranges by grade: ป.1 to 100, ป.2 to 1,000, ป.3 to 100,000, ป.4 above 100,000. ป.5–ป.6 have no numeration indicators. Scientific notation moves to `21_Exponents_and_Scientific_Notation`.

**Content rules:**

{{RULES:01_Numbers_and_Numeration}}

---

## 5 | [[02_Arithmetic_Operations]]

{{FM:02_Arithmetic_Operations}}

{{IND:02_Arithmetic_Operations}}

**Content rules:**

{{RULES:02_Arithmetic_Operations}}

---

## 6 | [[03_Factors_Multiples_and_Number_Theory]]

{{FM:03_Factors_Multiples_and_Number_Theory}}

{{IND:03_Factors_Multiples_and_Number_Theory}}

**Guidance:** Factors, primes, prime factorization, GCD (ห.ร.ม.) and LCM (ค.ร.น.) are all **ป.6** (`ค1.1 ป.6/4-6`). Earlier and later rows become background or enrichment.

**Content rules:**

{{RULES:03_Factors_Multiples_and_Number_Theory}}

---

## 7 | [[04_Integers]]

{{FM:04_Integers}}

{{IND:04_Integers}}

**Guidance:** This is a **support note**: integers are the first half of `ค1.1 ม.1/1` (home [[07_Rational_Numbers]]). Section 1: primary bands carry the "_No indicators…_" line (negative numbers are not taught before ม.1); the ม.1 row describes integers and links [[07_Rational_Numbers]] for the code. Keep `standards: []`.

**Content rules:**

{{RULES:04_Integers}}

---

## 8 | [[05_Fractions]]

{{FM:05_Fractions}}

{{IND:05_Fractions}}

**Content rules:**

{{RULES:05_Fractions}}

---

## 9 | [[06_Decimals]]

{{FM:06_Decimals}}

{{IND:06_Decimals}}

**Content rules:**

{{RULES:06_Decimals}}

---

## 10 | [[07_Rational_Numbers]]

{{FM:07_Rational_Numbers}}

{{IND:07_Rational_Numbers}}

**Guidance:** ม.1 = integers and rational numbers (`ค1.1 ม.1/1`); ม.2 = real numbers, square roots and cube roots, irrational numbers (`ค1.1 ม.2/2`). Exponents now live in `21_Exponents_and_Scientific_Notation`.

**Content rules:**

{{RULES:07_Rational_Numbers}}

---

## 11 | [[08_Percentages]]

{{FM:08_Percentages}}

{{IND:08_Percentages}}

**Content rules:**

{{RULES:08_Percentages}}

---

## 12 | [[09_Ratios_and_Proportions]]

{{FM:09_Ratios_and_Proportions}}

{{IND:09_Ratios_and_Proportions}}

**Guidance:** Move ratio introduction from ป.5 to **ป.6** (`ค1.1 ป.6/2-3`, `ค1.1 ป.6/11`); the ป.5 row is the unitary method, บัญญัติไตรยางศ์ (`ค1.1 ป.5/2`); ม.1 is ratio, proportion and percent applications (`ค1.1 ม.1/3`). No indicators at ม.2–ม.3: mark that content enrichment.

**Content rules:**

{{RULES:09_Ratios_and_Proportions}}

---

## 13 | Official Core Content for These Notes

The official core-content lists (สาระการเรียนรู้แกนกลาง) for every grade cell homed in this WP, once each. A cell's list covers the whole standard at that grade, so it may include topics owned by other notes.

{{CONTENT_WP:MATH-WP04}}

---

## 14 | Acceptance Criteria

- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP04` → PASS (the checker fails any code placed in another grade's row)
- [ ] Global gates G1–G8 met; the auditor spot-checks every note's section 1 against the indicator tables above
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## 15 | Hand-offs Expected

- none for the baseline (MATH-WP08 updates the map after the new notes exist); list any cross-links you want added to notes you do not own

---

## 16 | Completion Report

_(Implementer fills this in. Format: [[01_Mathematics_Authoring_Spec]] §8.)_

## 17 | Audit Notes

_(Auditor only.)_
