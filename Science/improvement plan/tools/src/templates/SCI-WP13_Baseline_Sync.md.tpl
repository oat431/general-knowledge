---
type: work-package
id: SCI-WP13
title: "Baseline sync (body-of-knowledge) and README"
status: ready
priority: P3
closes: [F12, F13]
depends: "all other WPs 🟦 Submitted or ✅"
owner: ""
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP13: Baseline Sync (body-of-knowledge) and README

> **Goal:** after the content work lands, make the baseline describe it: map the new notes, fix baseline links and labels, and update counts. This is the **only** WP allowed to edit `body-of-knowledge/`.
> **Closes:** F12 🟡 (baseline broken links), F13 🟡 (Earth Science span) · **Priority:** P3 · **Depends on:** all other WPs submitted · **Size:** ~10 file edits + 1 new overview
> **Read first:** [[Science - Overview]] · every other WP's Completion Report (**Hand-offs** sections)

---

## 1 | Rule of This WP

The baseline holds **facts and mappings only**. Do not add coverage marks (✅ 🟨 ❌), gap lists or recommendations to `body-of-knowledge/`; those belong in `Audit/`.

## 2 | Scope

| File | Change |
|---|---|
| `body-of-knowledge/Science/Science - Overview.md` | Map the 8 new notes into the strand detail tables, the additional-layer tables, the 10-standards table and the reverse index; list `06_Design and Technology - Overview` among the children |
| `body-of-knowledge/Science/06_Design and Technology - Overview.md` | **Create**, in the style of [[05_Computer Science - Overview]]: ว4.1 ม.1–ม.5, links to [[22_Technology_and_Engineering]] and the new Advance note; `> **Parent map:**` line like its siblings |
| `body-of-knowledge/Science/00_Fundamental Science - Overview.md` | Add notes 23–25 (computing) to the concept areas; update counts |
| `body-of-knowledge/Science/01_Physics - Overview.md` | Add the elasticity and fluids note; year tables follow SCI-WP12's labels |
| `body-of-knowledge/Science/02_Chemistry - Overview.md` | Add the lab-skills note; year tables follow SCI-WP12 |
| `body-of-knowledge/Science/03_Biology - Overview.md` | Year tables follow SCI-WP12 and SCI-WP07 |
| `body-of-knowledge/Science/04_Earth Science - Overview.md` | Add notes 11 and 12; span **ม.4–ม.6**; codes ว341–ว343 (F13) |
| `body-of-knowledge/Science/Physics/02_Thermodynamics_and_Waves_-_Overview.md` | `[[Fluid Mechanics]]` → the new elasticity and fluids note |
| `body-of-knowledge/Science/Earth Science/02_Astronomy_and_Environment - Overview.md` | `[[Natural Hazards]]` → [[03_Earthquakes_and_Volcanoes]]; `[[Natural Resources]]` → the new geologic resources note; `[[Space Exploration]]` → [[09_Solar_System_and_Astronomy]]; `[[Stars and Galaxies]]` → [[23_Astrophysics_and_Cosmology]] (keep the old text as the alias) |
| `body-of-knowledge/Body of Knowledge - Overview.md` | Earth Science row: drop "ว341 (elective)", use ว341–ว343 and ม.4–ม.6; update topic counts |
| `README.md` | Science and body-of-knowledge file counts |
| Any content note | Convert backticked new-note names (left by other WPs) into wikilinks, only where a Hand-off asks for it |

## 3 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP13` → PASS (baseline checks: new notes mapped, parent overviews list them, zero unresolved links in `body-of-knowledge/Science/`, Earth span fixed, no "ว341 (elective)", README count matches disk)
- [ ] `python "Science/improvement plan/tools/science_check.py" --all` → PASS for every WP (nothing regressed)
- [ ] No coverage marks added to the baseline

---

## 4 | Completion Report

_(Implementer fills this in.)_

## 5 | Audit Notes

_(Auditor only.)_
