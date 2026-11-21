---
type: work-package
id: SCI-WP12
title: "Advance metadata and year alignment"
status: ready
priority: P2
closes: [F15, F11, F12, F10]
depends: "SCI-WP03 to SCI-WP07 claimed (file ownership settled)"
owner: ""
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

{{ADV_TABLE}}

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

{{OUT:โลก ม.5 G2:12-13}}

{{RULES:06_Weather_and_Climate}}

## 6 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP12` → PASS (warnings for `graph` mermaid are allowed)
- [ ] Global gates G1–G8 met
- [ ] Physics, Chemistry, Biology and Earth Science overviews in the baseline are **not** edited here (SCI-WP13 does that)

## 7 | Hand-offs Expected (for SCI-WP13)

- `03_Biology - Overview`, `01_Physics - Overview`, `02_Chemistry - Overview`, `04_Earth Science - Overview` and `Body of Knowledge - Overview`: their year-by-year topic tables must follow the new labels

---

## 8 | Completion Report

_(Implementer fills this in.)_

## 9 | Audit Notes

_(Auditor only.)_
