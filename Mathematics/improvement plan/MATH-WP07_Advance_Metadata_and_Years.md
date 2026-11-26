---
type: work-package
id: MATH-WP07
title: "Advance metadata, year alignment and content patches"
status: ready
priority: P2
closes: [F4, F7, F8]
depends: "MATH-WP03 claimed (file ownership settled)"
owner: ""
created: 2026-11-26
tags: [improvement-plan, mathematics, work-package]
---

# MATH-WP07: Advance Metadata, Year Alignment and Content Patches

> **Goal:** give all 23 existing Advance notes their official traceability metadata and the correct school year, and patch three thin topics.
> **Closes:** F7 🟡 (7 notes with the wrong year), F8 for Advance notes, F4 in part (radicals, law of sines and cosines) · **Priority:** P2 · **Size:** mostly frontmatter and section-1 edits, 3 content patches
> **Read first:** [[01_Mathematics_Authoring_Spec]] §3–4 · audit §8.2 in [[knowledge_audit_20261126_math-standards]]

---

## 1 | Why

Seven notes carry a year label (ค301/ค302/ค303 = ม.4/ม.5/ม.6) that disagrees with the official outcome year: trigonometry and sequences are labelled ม.4 but are ม.5–ม.6; analytic geometry is labelled ม.5 but is ม.4; limits, derivatives and integrals are labelled ม.5 but are ม.6 (audit F7). No Advance note cites the core indicators or additional outcomes it serves (F8).

## 2 | Scope

Every note in the table below. **Not** in scope: `24_Interest_and_Time_Value_of_Money` (created by MATH-WP03).

⚠️ marks a note whose year label changes.

| Note | course_codes now | course_codes target | Year headings in "## 1" | standards | outcomes |
|---|---|---|---|---|---|
| [[01_Sets_and_Logic]] | [ค301] | [ค301] | ม.4 | ค1.1 ม.4/1 | พีชคณิต ม.4 G1/1-2 |
| [[02_Real_Numbers_and_Inequalities]] | [ค301] | [ค301] | ม.4 | [] | พีชคณิต ม.4 G1/3, พีชคณิต ม.4 G3/2-3 |
| [[03_Algebraic_Expressions]] | [ค301] | [ค301] | ม.4 | [] | พีชคณิต ม.4 G3/1 |
| [[04_Systems_of_Equations]] | [ค301] | keep (enrichment) | keep | [] | [] |
| [[05_Functions]] | [ค301] | [ค301] | ม.4 | ค1.2 ม.5/1 | พีชคณิต ม.4 G2/1-2 |
| [[06_Exponential_and_Logarithmic_Functions]] | [ค301] | [ค301] | ม.4 | ค1.1 ม.5/1 | พีชคณิต ม.4 G2/3, พีชคณิต ม.4 G3/4 |
| [[07_Trigonometric_Functions]] | [ค301] | [ค302] ⚠️ | ม.5 | [] | พีชคณิต ม.5 G2/1 |
| [[08_Sequences_and_Series]] | [ค301] | [ค303] ⚠️ | ม.6 | ค1.2 ม.5/2 | พีชคณิต ม.6 G2/1-4 |
| [[09_Trigonometric_Equations]] | [ค301] | [ค302] ⚠️ | ม.5 | [] | พีชคณิต ม.5 G3/1-2 |
| [[10_Complex_Numbers]] | [ค302] | [ค302] | ม.5 | [] | พีชคณิต ม.5 G1/1-2, พีชคณิต ม.5 G3/6 |
| [[11_Matrices_and_Determinants]] | [ค302] | [ค302] | ม.5 | [] | พีชคณิต ม.5 G3/3-5 |
| [[12_Analytic_Geometry]] | [ค302] | [ค301] ⚠️ | ม.4 | [] | เรขาคณิต ม.4 G1/1 |
| [[13_Vectors]] | [ค302] | [ค302] | ม.5 | [] | เรขาคณิต ม.5 G1/1-2 |
| [[14_Limits_and_Continuity]] | [ค302] | [ค303] ⚠️ | ม.6 | [] | แคลคูลัส ม.6 G1/1 |
| [[15_Differentiation]] | [ค302] | [ค303] ⚠️ | ม.6 | [] | แคลคูลัส ม.6 G1/2 |
| [[16_Integration]] | [ค302] | [ค303] ⚠️ | ม.6 | [] | แคลคูลัส ม.6 G1/3 |
| [[17_Probability]] | [ค302] | [ค302] | ม.5 | ค3.2 ม.4/1-2 | สถิติ ม.5 G1/1-2 |
| [[18_Probability_Distributions]] | [ค303] | [ค303] | ม.6 | [] | สถิติ ม.6 G1/1 |
| [[19_Statistics]] | [ค303] | [ค303] | ม.6 | ค3.1 ม.6/1 | [] |
| [[20_Discrete_Mathematics]] | [ค303] | keep (enrichment) | keep | [] | [] |
| [[21_Mathematical_Reasoning]] | [ค303] | keep (enrichment) | keep | [] | [] |
| [[22_Linear_Programming]] | [ค303] | keep (enrichment) | keep | [] | [] |
| [[23_Differential_Equations]] | [ค303] | keep (enrichment) | keep | [] | [] |

## 3 | Tasks (per note)

1. **Frontmatter:** set `standards`, `outcomes`, `course_codes` exactly as in the table (copy the list syntax from [[01_Mathematics_Authoring_Spec]] §4); add `enrichment: true` for the five enrichment notes; add `updated:`.
2. **Section 1 "Course Coverage":** the `### ม.X (code)` headings must be exactly the years in the table. Under each year heading, add the line `Official outcomes:` followed by that year's outcome ranges in backticks. Add `### Core indicators (every student)` listing the note's core ranges with one line each, when the note has any and they are not already under a year heading. When a year changes, move the content under the new heading and fix the code in parentheses.
3. **Grade mentions elsewhere:** fix any "in ม.4 we learn…" sentences that now contradict the year.
4. **Enrichment notes** ([[04_Systems_of_Equations]], [[20_Discrete_Mathematics]], [[21_Mathematical_Reasoning]], [[22_Linear_Programming]], [[23_Differential_Equations]]): add one line under the H1 blockquote saying why the note is enrichment and where the official home of the related indicators is (see the reasons in [[Mathematics - Overview]], reverse index).
5. **Do not** move content between notes or rename files.

## 4 | Content Patches (F4)

### 4.1 [[06_Exponential_and_Logarithmic_Functions]]: radicals and rational exponents

Core `ค1.1 ม.5/1` asks for radicals (จำนวนจริงในรูปกรณฑ์) and exponents with rational exponents. Add a section before the exponential functions: $\sqrt[n]{a}$, $a^{\frac{m}{n}} = \sqrt[n]{a^m}$, laws for rational exponents, simplifying and rationalizing radicals, with worked examples.

- [ ] **radicals (กรณฑ์)**: at least 2 match(es) of `กรณฑ์|radical`
- [ ] **rational exponents**: at least 2 match(es) of `\^\{\\frac|\\sqrt\[n\]|rational exponent|เลขชี้กำลังเป็นจำนวนตรรกยะ`

### 4.2 [[09_Trigonometric_Equations]]: law of sines and law of cosines

`พีชคณิต ม.5 G3/2` asks students to use the law of cosines and the law of sines (กฎของโคไซน์และกฎของไซน์) to solve problems. Add a section with both laws, when to use each (SSA ambiguity mentioned), area $\frac{1}{2}ab\sin C$, and at least two worked problems (a surveying or navigation context).

- [ ] **law of sines (กฎของไซน์)**: at least 2 match(es) of `กฎของไซน์|law of sines`
- [ ] **law of cosines (กฎของโคไซน์)**: at least 2 match(es) of `กฎของโคไซน์|law of cosines`

### 4.3 [[05_Functions]]: step functions

Core `ค1.2 ม.5/1` lists linear, quadratic, step and exponential functions. Make sure step functions (ฟังก์ชันขั้นบันได) have a short section with a Thai example (postage or parking fees).

- [ ] **step functions (ฟังก์ชันขั้นบันได)**: at least 2 match(es) of `ขั้นบันได|step function`

## 5 | Acceptance Criteria

- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP07` → PASS
- [ ] Global gates G1–G8 met; every patched formula and worked example recomputed
- [ ] The baseline overviews are **not** edited here (MATH-WP08 does that)

## 6 | Hand-offs Expected (for MATH-WP08)

- `01_Advance Mathematics (Sci-Math) - Overview` and `Body of Knowledge - Overview`: year-by-year topic tables must follow the new labels

---

## 7 | Completion Report

_(Implementer fills this in. Format: [[01_Mathematics_Authoring_Spec]] §8.)_

## 8 | Audit Notes

_(Auditor only.)_
