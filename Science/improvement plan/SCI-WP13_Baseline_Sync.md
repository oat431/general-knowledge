---
type: work-package
id: SCI-WP13
title: "Baseline sync (body-of-knowledge) and README"
status: audited
priority: P3
closes: [F12, F13]
depends: "all other WPs 🟦 Submitted or ✅"
owner: "edu-agent/WP13"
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

- **Owner:** edu-agent/WP13
- **Date:** 2026-11-25
- **Files created:** `body-of-knowledge/Science/06_Design and Technology - Overview.md`
- **Files edited:**
  - `body-of-knowledge/Science/Science - Overview.md`: children line now lists `06_Design and Technology - Overview`; seven overviews and the vault lens counts (25 Fundamental, 6 tracks, 90 Advance notes); 10-standards table homes for ว4.1 (both notes) and ว4.2 (notes 23-25 plus `Advance/Computer Science`); ว4.1 ม.4 and ม.5 rows linked to `01_Engineering_Design_and_Technology_Projects`; ว4.2 ป.1 to ม.3 rows linked to notes 23-25; additional-layer tables for Chemistry group 3 (`21_Lab_Skills...`), Physics group 4 (`24_Elasticity...`), Earth groups 1 (`12_Geologic...`) and 3 (`11_Celestial...`); reverse index extended to all 8 new notes and its header widened from "Vault note (Fundamental)" to "Vault note"; Knowledge Connections gained the new overview
  - `body-of-knowledge/Science/00_Fundamental Science - Overview.md`: counts 22 to 25, new "Computing Science (ว4.2)" group with notes 23-25, three progression rows, computing rows in the ม.4-ม.6 hand-over table, reading path and Related links
  - `body-of-knowledge/Science/01_Physics - Overview.md`: counts 23 to 24; `24_Elasticity_and_Fluid_Mechanics` added; the three year groups regrouped to WP12 labels (01-06 ม.4; 07-09, 11-12, 16-17 ม.5; 10, 13-15, 18-24 ม.6) with Topic Distribution and prerequisites matched
  - `body-of-knowledge/Science/02_Chemistry - Overview.md`: counts 20 to 21; `21_Lab_Skills_Safety_and_Problem_Solving` added; `07_Gases` moved to the ม.5 group per WP12 and Topic Distribution matched
  - `body-of-knowledge/Science/03_Biology - Overview.md`: year groups rebuilt from WP12/WP07 (08_Evolution and 18_Biotechnology to ม.4; 09_Diversity_of_Life and 10_Microbiology to ม.6; 14_Immune_System to ม.5; 12_Animal_Biology and 13_Human_Body_Systems split across ม.5 and ม.6), with Topic Distribution and prerequisites matched
  - `body-of-knowledge/Science/04_Earth Science - Overview.md`: span ม.4 to ม.6, codes ว341 (ม.4), ว342 (ม.5), ว343 (ม.6), counts 10 to 12, `11_Celestial_Sphere_and_Timekeeping` and `12_Geologic_Resources_and_Maps` added, Topic Distribution by year and reading paths updated
  - `body-of-knowledge/Science/Physics/02_Thermodynamics_and_Waves_-_Overview.md`: `[[Fluid Mechanics]]` re-pointed to `[[24_Elasticity_and_Fluid_Mechanics]]` with the old wording kept as the alias; category line moved to ม.5 to ม.6, ว302 to ว303
  - `body-of-knowledge/Science/Earth Science/02_Astronomy_and_Environment - Overview.md`: `[[Natural Hazards]]` to `[[03_Earthquakes_and_Volcanoes]]`, `[[Natural Resources]]` to `[[12_Geologic_Resources_and_Maps]]`, `[[Space Exploration]]` to `[[09_Solar_System_and_Astronomy]]`, `[[Stars and Galaxies]]` to `[[23_Astrophysics_and_Cosmology]]`, old wording kept as aliases; category line moved to ว342, ว343
  - `body-of-knowledge/Science/Earth Science/01_Geology_and_Atmosphere - Overview.md`: category label "ว341, elective" to "ว341, ม.4" (no other text)
  - `body-of-knowledge/Body of Knowledge - Overview.md`: Science 6 areas to 7 (fundamental plus 6 specialized), Earth Science row ว341 to ว341-ว343 and ม.4 to ม.6, Design and Technology row added, topic counts updated (Fundamental Science 25, Physics 24, Chemistry 21, Earth 12, totals 45/114/159), both mermaid diagrams gained a Design and Technology node, Earth table rebuilt by year
  - `README.md`: Science count 114 to 122, body-of-knowledge count 61 to 62, folder descriptions name Design and Technology and Earth codes to ว343
  - `Science/Fundamental/23_Algorithms_and_Programming.md`, `Science/Fundamental/24_Data_and_Information.md`, `Science/Fundamental/25_Digital_Safety_and_Media_Literacy.md`: the six backticked cross-references to the other two notes converted to wikilinks, no other text changed
  - this brief (frontmatter status and owner, this report)
- **Checker:** `--wp SCI-WP13` -> PASS (19 pass, 0 warn, 0 fail), exit 0; `--all` -> PASS for SCI-WP01 to SCI-WP13, exit 0
- **Mermaid parsed:** yes, mermaid 12.3.0 under jsdom: 6 blocks across `06_Design and Technology - Overview`, `Body of Knowledge - Overview`, `00_Fundamental Science - Overview` and `03_Biology - Overview`, all parsed
- **Hand-offs:** none
- **Open questions:**
  - ว4.1 has no subject code in the 2560 indicator book, so the new overview's "Course Codes" line says none rather than inventing a ว3xx code.
  - `05_Computer Science - Overview` still says "~10 topics" while the vault holds 12 Advance notes; left untouched because this WP only owns the listed files.
  - The Physics and Chemistry topic groups were regrouped by year because SCI-WP12's hand-off asks every year table to follow the new labels; no note text was changed.


## 5 | Audit Notes

**Audited 2026-11-25.** Checker PASS, 0 fail; gates G1-G8 verified. See [[knowledge_audit_20261125_science-standards-reaudit]] for the closure table and per-package verdict.
