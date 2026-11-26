---
type: work-package
id: MATH-WP08
title: "Baseline sync (body-of-knowledge) and README"
status: ready
priority: P3
closes: [F9]
depends: "all other WPs 🟦 Submitted or ✅"
owner: ""
created: 2026-11-26
tags: [improvement-plan, mathematics, work-package]
---

# MATH-WP08: Baseline Sync (body-of-knowledge), Cheat Sheets and README

> **Goal:** after the content work lands, make the baseline describe it: map the ten new notes, update the overviews and year tables, fix the cheat sheets' Thai, and update counts. This is the **only** WP allowed to edit `body-of-knowledge/`.
> **Closes:** F9 🟡 · **Priority:** P3 · **Depends on:** all other WPs submitted · **Size:** ~6 file edits + 6 cheat-sheet fixes
> **Read first:** [[Mathematics - Overview]] · every other WP's Completion Report (**Hand-offs** sections)

---

## 1 | Rule of This WP

The baseline holds **facts and mappings only**. Do not add coverage marks (✅ 🟨 ❌), gap lists or recommendations to `body-of-knowledge/`; those belong in `Audit/`.

## 2 | Scope

| File | Change |
|---|---|
| `body-of-knowledge/Mathematics/Mathematics - Overview.md` | Replace the "current note" links with the ten new notes in the strand tables, the additional-layer table (ค1.3 ม.5) and the reverse index; add reverse-index rows for the new notes; update the vault-lens note counts |
| `body-of-knowledge/Mathematics/00_Fundamental Mathematics - Overview.md` | Add notes 21–29 to the concept areas and counts; remove em-dashes outside the H1; make grade claims match the realigned notes |
| `body-of-knowledge/Mathematics/01_Advance Mathematics (Sci-Math) - Overview.md` | Add note 24; year tables follow MATH-WP07's labels; remove em-dashes outside the H1 |
| `body-of-knowledge/Mathematics/0X … - Overview.md` (the 10 sub-overviews) | Only where a Hand-off asks, or where a link or year claim is now wrong |
| `body-of-knowledge/Body of Knowledge - Overview.md` | Mathematics rows: note counts and year labels |
| `Mathematics/Cheat_Sheet/01`–`06` | Replace the 17 broken `ควำ` with `ความ` (01: 1, 02: 1, 03: 2, 04: 8, 05: 4, 06: 1); in `07_Roadmap`, fix any grade claim that contradicts the realigned notes |
| `README.md` | Mathematics and body-of-knowledge file counts (count excludes `Mathematics/improvement plan/`) |
| Any content note | Convert backticked new-note names left by other WPs into wikilinks, only where a Hand-off asks for it |

## 3 | New notes to map

| New note | Folder | Created by |
|---|---|---|
| `21_Exponents_and_Scientific_Notation` | `Mathematics/Fundamental/` | MATH-WP01 |
| `22_Polynomials_and_Factoring` | `Mathematics/Fundamental/` | MATH-WP01 |
| `23_Quadratic_Equations_and_Functions` | `Mathematics/Fundamental/` | MATH-WP01 |
| `24_Systems_of_Linear_Equations` | `Mathematics/Fundamental/` | MATH-WP01 |
| `25_Time_and_Money` | `Mathematics/Fundamental/` | MATH-WP03 |
| `26_Geometric_Constructions` | `Mathematics/Fundamental/` | MATH-WP02 |
| `27_Geometric_Transformations` | `Mathematics/Fundamental/` | MATH-WP02 |
| `28_Similarity_and_Trigonometric_Ratios` | `Mathematics/Fundamental/` | MATH-WP02 |
| `29_Circle_Theorems` | `Mathematics/Fundamental/` | MATH-WP02 |
| `24_Interest_and_Time_Value_of_Money` | `Mathematics/Advance/` | MATH-WP03 |

## 4 | Acceptance Criteria

- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP08` → PASS (new notes mapped, parent overviews list them, no em-dashes outside the H1, zero unresolved links in `body-of-knowledge/Mathematics/`, no `ควำ` in cheat sheets, README counts match disk)
- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --all` → PASS for every WP (nothing regressed)
- [ ] No coverage marks added to the baseline

---

## 5 | Completion Report

_(Implementer fills this in. Format: [[01_Mathematics_Authoring_Spec]] §8.)_

## 6 | Audit Notes

_(Auditor only.)_
