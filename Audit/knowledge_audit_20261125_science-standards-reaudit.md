---
type: knowledge-audit
vault: "F:/obsidian_note/general-knowledge"
baseline: "body-of-knowledge/Science/Science - Overview.md"
audited_on: 2026-11-25
auditor: "Edu (Educator)"
scope: "re-audit of the Science vault after SCI-WP01 to SCI-WP13 against the official 2560 standards (415 core indicators, 315 learning outcomes, 22 outcome cells)"
supersedes: "knowledge_audit_20261122_science-standards"
---

# Re-Audit: Science vs Official Standards (2026-11-25)

> **Baseline:** [[Science - Overview]] (standard x grade map, revised 2560)
> **Previous audit:** [[knowledge_audit_20261122_science-standards]] (F1–F15 opened)
> **Plan closed:** [[00_Science_Improvement_Plan]] (13 work packages)
> **Audited content:** `Science/Fundamental/` (25 notes) + `Science/Advance/` (6 tracks, 90 notes)
> **Method:** run the plan checker, recompute indicator-level coverage from frontmatter and section 1, verify grade-row placement with an independent script, parse every mermaid block with mermaid 11, scan every note for unresolved links and Thai QA, then read every new note in full and at least one note per work package for accuracy.

---

## 0 | Executive Summary

| Axis | 2026-11-22 | 2026-11-25 | Verdict |
|---|---|---|---|
| Core indicators claimed by a passing home note | 0/415 (0%) | **415/415 (100%)** | 🟢 Closed |
| Additional outcome cells claimed | 0/22 | **22/22** | 🟢 Closed |
| Notes citing a standard code | 0 of 107 | **115 of 115** | 🟢 Closed |
| Fundamental grade placement | 7 of 7 sampled wrong | **24 of 24 notes: every range in its own grade row** | 🟢 Closed |
| Advance year labels | 12 notes wrong, Earth on one code | **90 notes aligned** | 🟢 Closed |
| Unresolved wikilinks in `Science/` | 8 | **0 (122 files scanned)** | 🟢 Closed |
| Mermaid blocks that parse | not measured | **128 of 128** | 🟢 Closed |
| Thai QA (broken `ความ`, doubled marks, CJK) | present | **0 findings** | 🟢 Closed |

**Bottom line:** every finding F1–F15 from the 2026-11-22 audit is closed and evidenced. The vault now covers the whole 2560 science curriculum at indicator level, from ป.1 to ม.6, with traceability in every note.

---

## 1 | Verification Evidence

Commands run from the vault root on 2026-11-25.

| Check | Command | Result |
|---|---|---|
| Work-package gates G1–G6 | `python "Science/improvement plan/tools/science_check.py" --all` | exit 0; WP01 35, WP02 19, WP03 16, WP04 13, WP05 15, WP06 12, WP07 8, WP08 15, WP09 11, WP10 23, WP11 9, WP12 224, WP13 19 pass, 0 fail |
| Indicator coverage | `… --coverage` | 415/415 core indicators (100%); 22/22 outcome cells |
| Grade-row placement (G2) | independent script parsing each `## 1 \| Grade Band Breakdown` row | 24/24 Fundamental notes: every range in the row of its own grade, exactly once |
| Mermaid parse (G7) | mermaid 11 + jsdom `mermaid.parse()` on every block | 128 blocks in 122 notes, 0 failed |
| Links, Thai QA, CJK, LaTeX (G4, G5) | vault-wide scan of `Science/` | 0 unresolved links, 0 Thai issues, 0 CJK, 0 double backslashes |
| Baseline links (F12) | checker `--wp SCI-WP13` + scan of `body-of-knowledge/Science/` | 0 unresolved links |
| Accuracy (G8) | full read of all 8 new notes plus spot-reads of 02, 07, 09, 13, 19, 22 and the new sections of 09 | 2 corrections applied (see §5) |

---

## 2 | Closure Table F1–F15

| Finding | Severity | Closed by | Evidence |
|---|---|---|---|
| **F1** ว4.2 Computing ป.1–ป.6 has no note | 🔴 | SCI-WP01 | [[23_Algorithms_and_Programming]], [[24_Data_and_Information]], [[25_Digital_Safety_and_Media_Literacy]] created; 40 primary/lower-secondary indicators homed; coverage row ว4.2 = 43/43 including ม.4–ม.6 |
| **F2** ว4.2 ม.1–ม.3 only at ม.4+ depth | 🟡 | SCI-WP01 | The three notes carry grade rows for ป.1 to ม.3 in the official wording (e.g. ป.3 uses แสดงอัลกอริทึม, ม.1 uses แนวคิดเชิงนามธรรม, ม.3 the application project) |
| **F3** ว4.1 ม.4–ม.5 has no note | 🔴 | SCI-WP02 | [[01_Engineering_Design_and_Technology_Projects]] created for ว4.1 ม.4/1-5 and ม.5/1; ว4.1 coverage 21/21 |
| **F4** ว4.1 ม.1–ม.3 thin | 🟡 | SCI-WP02 | [[22_Technology_and_Engineering]] rebuilt: section 1 cites all 15 indicators and the note now has 16 sections (system, design process, mechanisms, electronics, materials, structures, community problems, safety) |
| **F5** Physics fluids and elasticity | 🟡 | SCI-WP03 | [[24_Elasticity_and_Fluid_Mechanics]]: Bernoulli 11 mentions, Young's modulus 5, buoyancy 10; five worked problem types with arithmetic verified |
| **F6** Chemistry lab practice and safety | 🟡 | SCI-WP04 | [[21_Lab_Skills_Safety_and_Problem_Solving]]: GHS/SDS/ความปลอดภัย 20 mentions, spill flowchart, first aid, report format, ม.6 integrated project |
| **F7** Positional astronomy and star maps | 🟡 | SCI-WP05 + SCI-WP11 | [[11_Celestial_Sphere_and_Timekeeping]] (celestial sphere 5, parallax 8) and the star-map patch in [[21_Solar_System_and_Astronomy]] (7 mentions) |
| **F8** Topographic maps and petroleum | 🟡 | SCI-WP06 | [[12_Geologic_Resources_and_Maps]]: petroleum 7, topographic map 5, contour 10; Thai examples (Gulf gas, Mae Moh, Doi Inthanon) |
| **F9** Origin of life and dichotomous keys | 🟡 | SCI-WP07 | [[09_Diversity_of_Life]]: first cells 4, RNA world, Miller–Urey 2008 reanalysis, endosymbiosis 6, dichotomous key 6 with a valid eight-organism key |
| **F10** Thin Fundamental topics | 🟢 | SCI-WP08 to WP11, WP12 | Patches present: bioaccumulation (4), polymers/ceramics/composites (9 each), liquid pressure (5), buoyancy (8), moment (4), static friction (3), penumbra (8), illuminance (8), diode (9), transistor (4), LED (8), weather forecasting (12), star map (7), weather-map symbols and station models in [[06_Weather_and_Climate]] |
| **F11** No note cites a standard code | 🟡 | every WP | `standards:` present in 115 of 115 content notes; `outcomes:` in 77 of 90 Advance notes (12 Computer Science notes and the D&T note legitimately carry none) |
| **F12** Broken links | 🟡 | SCI-WP12 + SCI-WP13 | 3 content links repaired (10_Climate_Change_and_Environment, 04_Intermolecular_Forces, 12_Digital_Citizenship); 4 baseline links re-pointed; vault scan 0 unresolved in 122 notes |
| **F13** Earth Science span mislabeled | 🟡 | SCI-WP13 | [[04_Earth Science - Overview]] now reads ม.4–ม.6 with ว341/ว342/ว343; no "ว341 (elective)" left anywhere in the baseline |
| **F14** Fundamental grade bands misplaced | 🔴 | SCI-WP08, 09, 10, 11 | 22 notes rebuilt from the official indicators; independent placement script passes 24/24 |
| **F15** Advance year labels misplaced | 🟡 | SCI-WP12 (+ WP07) | 84 notes realigned to the official year and course code; [[09_Diversity_of_Life]] moved to ม.6 (ว323) |

---

## 3 | Work-Package Verdicts

| WP | Package | Checker | Verdict |
|---|---|---|---|
| SCI-WP01 | Computing Science ป.1–ม.3 | PASS 35/0/0 | ✅ Audited |
| SCI-WP02 | Design and Technology ม.1–ม.5 | PASS 19/0/0 | ✅ Audited |
| SCI-WP03 | Elasticity and Fluid Mechanics | PASS 16/0/0 | ✅ Audited |
| SCI-WP04 | Lab Skills, Safety and Problem Solving | PASS 13/0/0 | ✅ Audited |
| SCI-WP05 | Celestial Sphere and Timekeeping | PASS 15/0/0 | ✅ Audited |
| SCI-WP06 | Geologic Resources and Maps | PASS 12/0/0 | ✅ Audited |
| SCI-WP07 | Origin of Life and Dichotomous Keys | PASS 8/0/0 | ✅ Audited |
| SCI-WP08 | Realign Life Science (02–08) | PASS 15/0/0 | ✅ Audited |
| SCI-WP09 | Realign Chemistry (09–12) | PASS 11/0/0 | ✅ Audited |
| SCI-WP10 | Realign Physics (13–18) | PASS 23/0/0 | ✅ Audited |
| SCI-WP11 | Realign Earth, Space and Process (01, 19–21) | PASS 9/0/0 | ✅ Audited |
| SCI-WP12 | Advance metadata and years | PASS 224/0/0 | ✅ Audited |
| SCI-WP13 | Baseline sync and README | PASS 19/0/0 | ✅ Audited |

---

## 4 | What the Vault Now Contains

| Area | Count | Notes |
|---|---|---|
| Fundamental notes | 25 | 01–22 plus the three computing notes 23–25 |
| Advance notes | 90 | Physics 24, Chemistry 21, Biology 20, Earth Science 12, Computer Science 12, Design and Technology 1 |
| Cheat sheets | 7 | Index, five subject sheets, roadmap |
| Total `Science/` notes | 122 | excludes `improvement plan/` |
| Notes with `standards` | 115/115 | every Fundamental and Advance note |
| Enrichment notes | 6 | Bioethics, Thermochemistry, Biochemistry, Qualitative Analysis, Special Relativity, Astrophysics |
| Mermaid blocks | 128 | all parse with mermaid 11 |

---

## 5 | Auditor Corrections and Accepted Deviations

**Corrections applied during the audit**

1. [[23_Algorithms_and_Programming]]: the BMI example labelled every value at or above 23 as อ้วน. Replaced with the Asia-Pacific cut-offs (18.5 ผอม, 23 น้ำหนักเกิน, 25 อ้วน) and a sentence explaining why the Thai classroom scale differs from the international one.
2. [[25_Digital_Safety_and_Media_Literacy]]: the two-hour recreational screen-time limit was attributed to WHO. WHO guidance for ages 5–17 recommends limiting recreational screen time without a two-hour figure; the row now reads "common paediatric guidance".
3. [[24_Elasticity_and_Fluid_Mechanics]]: the implementer had omitted two cross-links because it could not verify the targets; both notes exist, so `[[13_Forces_and_Motion]]` and `[[04_Intermolecular_Forces]]` were added.

**Accepted deviations**

| Note | Deviation | Why accepted |
|---|---|---|
| [[22_Technology_and_Engineering]] | 10.5 KB to 34 KB | The brief required five new sections for 15 indicators that previously had one passing mention; the alternative was deleting required content |
| [[09_Diversity_of_Life]] | 23 KB, above the 7–14 KB new-note band | An edited note homing all five ม.6 G2 outcomes plus two new topics |
| [[08_Heredity_and_Evolution]] | Keeps evolution as labelled enrichment although `ว1.3 ม.3/1-8` does not name it | Spec forbids renaming notes; the content is correct and labelled |
| [[10_Atoms_Elements_and_Compounds]] to [[12_Acids_Bases_and_Salts]] | `course_codes` still list the ม.1 codes | The spec template gives every Fundamental note the full six-code list; the codes are course containers, not grade claims, and section 1 carries the authoritative placement |
| [[06_Design and Technology - Overview]] | H1 uses an em-dash | Matches the six sibling overviews in `body-of-knowledge/Science/` |

---

## 6 | Tooling Note

`science_check.py` split wikilink targets with the pattern `r'\\?\|#'`, which only matches the literal sequence `|#`; an aliased link such as `[[16_Light\|Light]]` was therefore reported as unresolved. No current note uses an escaped pipe, so results were unaffected. Fixed on 2026-11-25 to `re.split(r'[|#]', raw.replace('\\', ''), 1)`; `--all` still exits 0.

---

## 7 | Remaining Risks and Suggested Follow-ups

| Item | Severity | Suggested action |
|---|---|---|
| Indicator text is quoted from the plan's reference, not re-read from the PDF for every cell | 🟢 | Spot-check a random 10 indicators against the OBEC PDF once a year |
| `Quotation`-style enrichment content in several notes is not tied to an indicator | 🟢 | Acceptable by design; the spec allows labelled enrichment |
| Thai terminology follows IPST usage as understood by the implementers | 🟡 | A Thai-teacher read of the new notes (23–25, Physics 24, Chemistry 21, Earth 11–12) would be the strongest final check |
| The vault has no index note for the computing strand inside `Science/` | 🟢 | Add `26_Computing_Science_Index` if the strand grows |
| `08_Heredity_and_Evolution` mixes two topics | 🟢 | Consider splitting evolution into an Advance note in a future plan, not now (renames break links) |

---

## 8 | Change Log

| Date | Change | By |
|---|---|---|
| 2026-11-25 | Re-audit after SCI-WP01–WP13; F1–F15 closed; 13 packages accepted | Edu |
