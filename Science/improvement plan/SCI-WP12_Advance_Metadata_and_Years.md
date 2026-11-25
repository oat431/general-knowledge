---
type: work-package
id: SCI-WP12
title: "Advance metadata and year alignment"
status: audited
priority: P2
closes: [F15, F11, F12, F10]
depends: "SCI-WP03 to SCI-WP07 claimed (file ownership settled)"
owner: "edu-agent/WP12"
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP12: Advance Metadata and Year Alignment

> **Goal:** give every existing Advance note (Physics, Chemistry, Biology, Earth Science, Computer Science) its official traceability metadata and the correct school year.
> **Closes:** F15 🟡 (12 notes with the wrong year, Earth with one code for 3 years), F11 for Advance notes, F12 (3 broken content links), F10 (weather-map symbols) · **Priority:** P2 · **Size:** mostly mechanical frontmatter and section-1 edits, 1 content patch
> **Read first:** [[01_Science_Authoring_Spec]] §3–4 · audit §8.2 in [[knowledge_audit_20261122_science-standards]]

---

## 1 | Why

The vault's year labels (`course_codes` ว3S1/ว3S2/ว3S3 = ม.4/ม.5/ม.6) disagree with the official outcome placement for 12 notes, and Earth Science uses ว341 for all ten notes (F15). No Advance note declares which official outcomes it serves (F11).

## 2 | Scope

Every note in the table below. **Not** in scope: notes owned by SCI-WP03 to SCI-WP07 (`24_Elasticity_and_Fluid_Mechanics`, `21_Lab_Skills_Safety_and_Problem_Solving`, `11_Celestial_Sphere_and_Timekeeping`, `12_Geologic_Resources_and_Maps`, [[09_Diversity_of_Life]]).

⚠️ marks a note whose year label changes.

| Note | Folder | course_codes now | course_codes target | Years for "## 1" | outcomes | standards |
|---|---|---|---|---|---|---|
| [[01_Cell_Biology]] | Biology | [ว321] | [ว321] | ม.4 | ชีววิทยา ม.4 G1 | [] |
| [[02_Cell_Membrane_and_Transport]] | Biology | [ว321] | [ว321] | ม.4 | ชีววิทยา ม.4 G1 | ว1.2 ม.4/1 |
| [[03_Biomolecules]] | Biology | [ว321] | [ว321] | ม.4 | ชีววิทยา ม.4 G1 | [] |
| [[04_Cell_Energy]] | Biology | [ว321] | [ว321] | ม.4 | ชีววิทยา ม.4 G1 | [] |
| [[05_Cell_Division]] | Biology | [ว321] | [ว321] | ม.4 | ชีววิทยา ม.4 G1 | [] |
| [[06_Molecular_Biology]] | Biology | [ว321] | [ว321] | ม.4 | ชีววิทยา ม.4 G2 | ว1.3 ม.4/1 |
| [[07_Genetics]] | Biology | [ว321] | [ว321] | ม.4 | ชีววิทยา ม.4 G2 | ว1.3 ม.4/2-4 |
| [[08_Evolution]] | Biology | [ว322] | [ว321] ⚠️ | ม.4 | ชีววิทยา ม.4 G2 | ว1.3 ม.4/6 |
| [[10_Microbiology]] | Biology | [ว322] | [ว323] ⚠️ | ม.6 | ชีววิทยา ม.6 G2 | [] |
| [[11_Plant_Biology]] | Biology | [ว322] | [ว322] | ม.5 | ชีววิทยา ม.5 G3 | ว1.2 ม.4/8-12 |
| [[12_Animal_Biology]] | Biology | [ว322] | [ว322, ว323] ⚠️ | ม.5, ม.6 | ชีววิทยา ม.5 G4, ชีววิทยา ม.6 G4 | [] |
| [[13_Human_Body_Systems]] | Biology | [ว322] | [ว322, ว323] ⚠️ | ม.5, ม.6 | ชีววิทยา ม.5 G4, ชีววิทยา ม.6 G4 | ว1.2 ม.4/2-4 |
| [[14_Immune_System]] | Biology | [ว323] | [ว322] ⚠️ | ม.5 | ชีววิทยา ม.5 G4 | ว1.2 ม.4/5-7 |
| [[15_Human_Reproduction_and_Development]] | Biology | [ว323] | [ว323] | ม.6 | ชีววิทยา ม.6 G4 | [] |
| [[16_Ecology]] | Biology | [ว323] | [ว323] | ม.6 | ชีววิทยา ม.6 G5 | ว1.1 ม.4/1-3 |
| [[17_Environmental_Science]] | Biology | [ว323] | [ว323] | ม.6 | ชีววิทยา ม.6 G5 | ว1.1 ม.4/4 |
| [[18_Biotechnology]] | Biology | [ว323] | [ว321] ⚠️ | ม.4 | ชีววิทยา ม.4 G2 | ว1.3 ม.4/5 |
| [[19_Behavioral_Biology]] | Biology | [ว323] | [ว323] | ม.6 | ชีววิทยา ม.6 G4 | [] |
| [[20_Bioethics]] | Biology | [ว323] | keep (enrichment) | - | [] (enrichment) | [] |
| [[01_Atomic_Structure]] | Chemistry | [ว311] | [ว311] | ม.4 | เคมี ม.4 G1 | ว2.1 ม.5/1-4 |
| [[02_Periodic_Table]] | Chemistry | [ว311] | [ว311] | ม.4 | เคมี ม.4 G1 | ว2.1 ม.5/5-7 |
| [[03_Chemical_Bonding]] | Chemistry | [ว311] | [ว311] | ม.4 | เคมี ม.4 G1 | ว2.1 ม.5/8-9, ว2.1 ม.5/12 |
| [[04_Intermolecular_Forces]] | Chemistry | [ว311] | [ว311] | ม.4 | เคมี ม.4 G1 | ว2.1 ม.5/10-11, ว2.1 ม.5/17 |
| [[05_Stoichiometry]] | Chemistry | [ว311] | [ว311] | ม.4 | เคมี ม.4 G2, เคมี ม.4 G3 | ว2.1 ม.5/20 |
| [[06_Solutions]] | Chemistry | [ว311] | [ว311] | ม.4 | เคมี ม.4 G3 | ว2.1 ม.5/13 |
| [[07_Gases]] | Chemistry | [ว311] | [ว312] ⚠️ | ม.5 | เคมี ม.5 G1 | [] |
| [[08_Acids_and_Bases]] | Chemistry | [ว312] | [ว312] | ม.5 | เคมี ม.5 G2 | [] |
| [[09_Chemical_Equilibrium]] | Chemistry | [ว312] | [ว312] | ม.5 | เคมี ม.5 G2 | [] |
| [[10_Ionic_Equilibrium]] | Chemistry | [ว312] | [ว312] | ม.5 | เคมี ม.5 G2 | [] |
| [[11_Thermochemistry]] | Chemistry | [ว312] | keep (enrichment) | - | [] (enrichment) | [] |
| [[12_Reaction_Kinetics]] | Chemistry | [ว312] | [ว312] | ม.5 | เคมี ม.5 G2 | ว2.1 ม.5/21-22 |
| [[13_Electrochemistry]] | Chemistry | [ว312] | [ว312] | ม.5 | เคมี ม.5 G2 | ว2.1 ม.5/23 |
| [[14_Organic_Fundamentals]] | Chemistry | [ว313] | [ว313] | ม.6 | เคมี ม.6 G1 | ว2.1 ม.5/14 |
| [[15_Organic_Reactions]] | Chemistry | [ว313] | [ว313] | ม.6 | เคมี ม.6 G1 | [] |
| [[16_Organic_Compounds_by_Functional_Group]] | Chemistry | [ว313] | [ว313] | ม.6 | เคมี ม.6 G1 | ว2.1 ม.5/16 |
| [[17_Polymers]] | Chemistry | [ว313] | [ว313] | ม.6 | เคมี ม.6 G1 | ว2.1 ม.5/15, ว2.1 ม.5/18-19 |
| [[18_Biochemistry]] | Chemistry | [ว313] | keep (enrichment) | - | [] (enrichment) | [] |
| [[19_Qualitative_Analysis]] | Chemistry | [ว313] | keep (enrichment) | - | [] (enrichment) | [] |
| [[20_Industrial_and_Applied_Chemistry]] | Chemistry | [ว313] | [ว313] | ม.6 | เคมี ม.6 G3 | [] |
| [[01_Computational_Thinking]] | Computer Science | [ว331] | keep | - | - | ว4.2 ม.4/1 |
| [[02_Data_Representation]] | Computer Science | [ว331] | keep | - | - | [] |
| [[03_Boolean_Logic]] | Computer Science | [ว331] | keep | - | - | [] |
| [[04_Programming_Fundamentals]] | Computer Science | [ว331] | keep | - | - | [] |
| [[05_Functions_and_Modularity]] | Computer Science | [ว332] | keep | - | - | [] |
| [[06_Algorithms]] | Computer Science | [ว332] | keep | - | - | [] |
| [[07_Data_Structures]] | Computer Science | [ว332] | keep | - | - | [] |
| [[08_Object_Oriented_Programming]] | Computer Science | [ว332] | keep | - | - | [] |
| [[09_Computer_Systems_and_Networks]] | Computer Science | [ว333] | keep | - | - | [] |
| [[10_Databases]] | Computer Science | [ว333] | keep | - | - | ว4.2 ม.5/1 |
| [[11_Artificial_Intelligence]] | Computer Science | [ว333] | keep | - | - | [] |
| [[12_Digital_Citizenship]] | Computer Science | [ว333] | keep | - | - | ว4.2 ม.6/1 |
| [[01_Minerals_and_Rocks]] | Earth Science | [ว341] | [ว341] | ม.4 | โลก ม.4 G1 | [] |
| [[02_Plate_Tectonics]] | Earth Science | [ว341] | [ว341] | ม.4 | โลก ม.4 G1 | ว3.2 ม.6/1-3 |
| [[03_Earthquakes_and_Volcanoes]] | Earth Science | [ว341] | [ว341] | ม.4 | โลก ม.4 G1 | ว3.2 ม.6/4-6 |
| [[04_Weathering_and_Erosion]] | Earth Science | [ว341] | [ว341] | ม.4 | โลก ม.4 G1 | [] |
| [[05_Earth_History]] | Earth Science | [ว341] | [ว341] | ม.4 | โลก ม.4 G1 | [] |
| [[06_Weather_and_Climate]] | Earth Science | [ว341] | [ว342] ⚠️ | ม.5 | โลก ม.5 G2 | ว3.2 ม.6/7-10, ว3.2 ม.6/14 |
| [[07_Oceanography]] | Earth Science | [ว341] | [ว342] ⚠️ | ม.5 | โลก ม.5 G2 | ว3.2 ม.6/11-12 |
| [[08_Water_Cycle_and_Hydrology]] | Earth Science | [ว341] | [ว342] ⚠️ | ม.5 | โลก ม.5 G2 | [] |
| [[09_Solar_System_and_Astronomy]] | Earth Science | [ว341] | [ว343] ⚠️ | ม.6 | โลก ม.6 G3 | ว3.1 ม.6/8-10 |
| [[10_Climate_Change_and_Environment]] | Earth Science | [ว341] | [ว342] ⚠️ | ม.5 | โลก ม.5 G2 | ว3.2 ม.6/13 |
| [[01_Measurement_and_Scientific_Method]] | Physics | [ว301] | [ว301] | ม.4 | ฟิสิกส์ ม.4 G1 | [] |
| [[02_Kinematics]] | Physics | [ว301] | [ว301] | ม.4 | ฟิสิกส์ ม.4 G1 | ว2.2 ม.5/1, ว2.2 ม.5/5 |
| [[03_Dynamics]] | Physics | [ว301] | [ว301] | ม.4 | ฟิสิกส์ ม.4 G1 | ว2.2 ม.5/2-4, ว2.2 ม.5/6 |
| [[04_Work_Energy_and_Power]] | Physics | [ว301] | [ว301] | ม.4 | ฟิสิกส์ ม.4 G1 | [] |
| [[05_Momentum]] | Physics | [ว301] | [ว301] | ม.4 | ฟิสิกส์ ม.4 G1 | [] |
| [[06_Rotational_Motion]] | Physics | [ว301] | [ว301] | ม.4 | ฟิสิกส์ ม.4 G1 | [] |
| [[07_Oscillations]] | Physics | [ว301] | [ว302] ⚠️ | ม.5 | ฟิสิกส์ ม.5 G2 | [] |
| [[08_Waves]] | Physics | [ว301] | [ว302] ⚠️ | ม.5 | ฟิสิกส์ ม.5 G2 | ว2.3 ม.5/3-4 |
| [[09_Sound]] | Physics | [ว301] | [ว302] ⚠️ | ม.5 | ฟิสิกส์ ม.5 G2 | ว2.3 ม.5/5-8 |
| [[10_Heat_and_Thermodynamics]] | Physics | [ว301] | [ว303] ⚠️ | ม.6 | ฟิสิกส์ ม.6 G4 | [] |
| [[11_Electrostatics]] | Physics | [ว302] | [ว302] | ม.5 | ฟิสิกส์ ม.5 G3 | [] |
| [[12_Electric_Circuits]] | Physics | [ว302] | [ว302] | ม.5 | ฟิสิกส์ ม.5 G3 | ว2.3 ม.5/2 |
| [[13_Magnetism]] | Physics | [ว302] | [ว303] ⚠️ | ม.6 | ฟิสิกส์ ม.6 G3 | ว2.2 ม.5/7-8 |
| [[14_Electromagnetic_Induction]] | Physics | [ว302] | [ว303] ⚠️ | ม.6 | ฟิสิกส์ ม.6 G3 | ว2.2 ม.5/9 |
| [[15_Electromagnetic_Waves]] | Physics | [ว302] | [ว303] ⚠️ | ม.6 | ฟิสิกส์ ม.6 G3 | ว2.3 ม.5/11-12 |
| [[16_Light_and_Optics]] | Physics | [ว302] | [ว302] | ม.5 | ฟิสิกส์ ม.5 G2 | ว2.3 ม.5/9-10 |
| [[17_Wave_Optics]] | Physics | [ว302] | [ว302] | ม.5 | ฟิสิกส์ ม.5 G2 | [] |
| [[18_Special_Relativity]] | Physics | [ว303] | keep (enrichment) | - | [] (enrichment) | [] |
| [[19_Quantum_Physics]] | Physics | [ว303] | [ว303] | ม.6 | ฟิสิกส์ ม.6 G4 | [] |
| [[20_Atomic_Physics]] | Physics | [ว303] | [ว303] | ม.6 | ฟิสิกส์ ม.6 G4 | [] |
| [[21_Nuclear_Physics]] | Physics | [ว303] | [ว303] | ม.6 | ฟิสิกส์ ม.6 G4 | ว2.1 ม.5/24-25, ว2.3 ม.5/1 |
| [[22_Particle_Physics]] | Physics | [ว303] | [ว303] | ม.6 | ฟิสิกส์ ม.6 G4 | ว2.2 ม.5/10 |
| [[23_Astrophysics_and_Cosmology]] | Physics | [ว303] | keep (enrichment) | - | [] (enrichment) | ว3.1 ม.6/1-7 |

## 3 | Tasks (per note)

1. **Frontmatter:** set `standards`, `outcomes`, `course_codes` exactly as in the table (copy the list syntax from [[01_Science_Authoring_Spec]] §4); add `enrichment: true` for enrichment notes; add `updated:`.
   - Physics, Chemistry, Biology, Earth: all three fields.
   - Computer Science: `standards` only; keep `course_codes` as they are; no `outcomes` field (computing has no official additional outcomes).
2. **Section 1 "Course Coverage":** the `### ม.X (code)` headings must be exactly the years in the "Years" column. When a year changes, move the content under the new heading and fix the code in parentheses. A two-year note gets two headings.
3. **Grade mentions elsewhere:** fix any "in ม.4 we learn…" sentences that now contradict the year.
4. **Do not** move content between notes or rename files.

## 4 | Broken Links to Repair (F12)

| Note | Broken link | Replace with |
|---|---|---|
| [[10_Climate_Change_and_Environment]] | `[[../../Advance/Chemistry/15_Environmental_Chemistry\|Chemistry: Environmental]]` | `[[20_Industrial_and_Applied_Chemistry\|Chemistry: Industrial and Environmental]]` |
| [[04_Intermolecular_Forces]] | `[[../../Advance/biology/04_Water_Properties\|Biology Water Properties]]` | `[[03_Biomolecules\|Biology: Water and Biomolecules]]` |
| [[12_Digital_Citizenship]] | `[[../../Foundation/Society/03_Ethics\|Social Science: Ethics]]` | `[[22_Applied_Ethics_Today\|Philosophy: Applied Ethics]]` |

## 5 | Content Patch (F10)

[[06_Weather_and_Climate]] must cover reading **weather-map symbols** and making a basic forecast from a weather map (official `โลก ม.5 G2/12-13`):

| Code | Official learning outcome (ผลการเรียนรู้) |
|---|---|
| `โลก ม.5 G2/12` | แปลความหมายสัญลักษณ์ลมฟ้าอากาศบนแผนที่อากาศ |
| `โลก ม.5 G2/13` | วิเคราะห์ และคาดการณ์ลักษณะลมฟ้าอากาศเบื้องต้นจากแผนที่อากาศและข้อมูลสารสนเทศอื่น ๆ เพื่อวางแผนในการประกอบอาชีพและการดำเนินชีวิตให้สอดคล้องกับสภาพลมฟ้าอากาศ |

- [ ] **weather map symbols**: at least 1 match(es) of `สัญลักษณ์ลมฟ้าอากาศ|weather symbol|station model`
- [ ] **weather map**: at least 2 match(es) of `แผนที่อากาศ|weather map`

## 6 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP12` → PASS (warnings for `graph` mermaid are allowed)
- [ ] Global gates G1–G8 met
- [ ] Physics, Chemistry, Biology and Earth Science overviews in the baseline are **not** edited here (SCI-WP13 does that)

## 7 | Hand-offs Expected (for SCI-WP13)

- `03_Biology - Overview`, `01_Physics - Overview`, `02_Chemistry - Overview`, `04_Earth Science - Overview` and `Body of Knowledge - Overview`: their year-by-year topic tables must follow the new labels

---

## 8 | Completion Report

- **Owner:** edu-agent/WP12
- **Date:** 2026-11-25
- **Files created:** none
- **Files edited:** 84 notes (all rows of the §2 table) plus this brief:
  - `Science/Advance/Biology/` 19 notes (01-20 except 09, which SCI-WP06 owns)
  - `Science/Advance/Chemistry/` 20 notes (01-20; 21 is SCI-WP04's)
  - `Science/Advance/Computer Science/` 12 notes (01-12)
  - `Science/Advance/Earth Science/` 10 notes (01-10; 11-12 are SCI-WP05's)
  - `Science/Advance/Physics/` 23 notes (01-23; 24 is SCI-WP03's)
  - What changed in each: `standards` / `outcomes` / `course_codes` set from the table, `updated: 2026-11-25` added, `enrichment: true` on the six keep (enrichment) notes (Bioethics, Thermochemistry, Biochemistry, Qualitative Analysis, Relativity, Astrophysics), Computer Science got `standards` only with `course_codes` untouched and no `outcomes`.
  - Section 1: year headings set to the Years column and the code in parentheses matched to `course_codes`; 17 notes changed year (Evolution, Microbiology, Immune System, Biotechnology, Gases, Weather and Climate, Oceanography, Water Cycle, Solar System, Climate Change, Oscillations, Waves, Sound, Heat and Thermodynamics, Magnetism, EM Induction, EM Waves), Animal Biology and Human Body Systems split into two headings (ม.5 + ม.6) with the table rows divided between them, and Earth Science 01-05 narrowed from the old `ม.4-ม.5` span to `ม.4`.
  - Grade/code mentions fixed: Human Body Systems ("At the ม.5 and ม.6 levels"), Oscillations (ว301 to ว302), Magnetism, EM Induction and EM Waves (ว302 to ว303).
  - Broken links repaired: Climate Change to `20_Industrial_and_Applied_Chemistry`, Intermolecular Forces to `03_Biomolecules`, Digital Citizenship to `22_Applied_Ethics_Today`.
  - Weather patch: Weather and Climate gained §3.5 Weather Maps and Station Models (station-model field table, chart symbols, four-step forecast, Thai monsoon context), 4 terminology rows, and section-1 scope mentioning weather-map symbols; the old climate section became §3.6. Rule counts now 10 for `สัญลักษณ์ลมฟ้าอากาศ|weather symbol|station model` and 11 for `แผนที่อากาศ|weather map`.
  - Hygiene: two pre-existing CJK characters removed (Microbiology: bacteriophage transliterated as แบคทีริโอเฟจ; Behavioral Biology: สังคม).
- **Checker:** `--wp SCI-WP12` → PASS (224 pass, 0 warn, 0 fail)
- **Mermaid parsed:** no. No mermaid block was added, edited or moved; existing blocks untouched.
- **Hand-offs:** SCI-WP13 must update the year-by-year tables in `01_Physics - Overview`, `02_Chemistry - Overview`, `03_Biology - Overview`, `04_Earth Science - Overview` and `Body of Knowledge - Overview` to the new labels (Earth Science is now ว341 for ม.4, ว342 for ม.5, ว343 for ม.6, not one code for three years).
- **Open questions:**
  - Enrichment notes have `-` in the Years column, so their section-1 year heading and `course_codes` were left as they were (Bioethics stays ม.6 with ว323, Biochemistry stays ม.6 with ว313, Thermochemistry stays ม.5, Relativity and Astrophysics stay ม.6). If SCI-WP13 wants a different convention, it needs a baseline change.
  - Earth Science 01-05 previously used the heading `ม.4-ม.5 (ว341, elective)`; the table's Years column says ม.4, so the heading is now `ม.4 (ว341)`. The note bodies still describe the elective as a two-semester course.
  - Physics 13-15 keep their old "Semester 1 / Semester 2" row labels now under a ม.6 heading; the checker does not gate semester labels, so only the year was changed.
  - `--all` at submission: WP01 to WP12 all PASS (WP04 and WP05 were completed by their own WPs while this one ran). WP13 (baseline) is not part of this WP and still fails its own checks.

## 9 | Audit Notes

**Audited 2026-11-25.** Checker PASS, 0 fail; gates G1-G8 verified. See [[knowledge_audit_20261125_science-standards-reaudit]] for the closure table and per-package verdict.
