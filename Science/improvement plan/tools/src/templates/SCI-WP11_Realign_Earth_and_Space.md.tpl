---
type: work-package
id: SCI-WP11
title: "Fundamental realignment: Earth, Space and Process Skills (01, 19–21)"
status: ready
priority: P1
closes: [F14, F10, F11]
depends: none
owner: ""
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP11: Fundamental realignment: Earth, Space and Process Skills (01, 19–21)

> **Goal:** put every topic in the three earth and space notes (19–21) and the cross-cutting Scientific Method note (01) into the grade where the official 2560 indicators place it, cite the indicator codes, and patch the thin topics.
> **Closes:** F14 🔴 (grade placement) for these notes, F10 🟢 (2 thin topic patches), F11 · **Priority:** P1 · **Depends on:** none · **Size:** 4 note edits
> **Read first:** [[01_Science_Authoring_Spec]] §2 (section 1 rules) · [[00_Science_Improvement_Plan]] · audit §8.1 in [[knowledge_audit_20261122_science-standards]]

---

## 1 | Why

The audit sampled 7 Fundamental notes and found **all 7** place topics in the wrong school year (F14), e.g. Ohm's law at ม.1 instead of ม.3. A parent following the note would talk about the wrong topic for the child's year. Rebuilding section 1 from the official indicators fixes this and makes the note traceable.

## 2 | Scope (files you own)

{{FUND_TABLE:SCI-WP11}}

All are existing notes: **edit, do not recreate**. Keep sections 2 onward unless a grade mention there is now wrong.

## 3 | Method (per note)

1. Read the note's indicator table below (official Thai text).
2. Rewrite **"## 1 | Grade Band Breakdown"** in the new format ([[01_Science_Authoring_Spec]] §2): one row per grade that has indicators, with the code range in the **Indicators** column, Scope and Key Skills taken from what the indicators ask for. Grades with no indicators get the one-line "_No indicators…_" note in their band.
3. Search sections 3+ for grade mentions (`ป.`, `ม.`) and fix any that contradict the table.
4. Content the indicators do **not** ask for may stay in sections 3+, labelled "(enrichment)"; it must not appear as a grade row in section 1.
5. Add the frontmatter fields (`standards`, `updated`).
6. Apply the thin-topic patch if the note has one.
7. Run `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP11`.

---

## 4 | [[01_Scientific_Method]]

{{FM:01_Scientific_Method}}

{{IND:01_Scientific_Method}}

**Note:** no indicators are homed here (process skills run through every standard). Set `standards: []`, keep section 1 as a grade-band summary of the science process skills (ทักษะกระบวนการทางวิทยาศาสตร์), and make sure it does not contradict the other notes' grade rows.

**Content rules:**

{{RULES:01_Scientific_Method}}

---

## 5 | [[19_Rocks_Minerals_Soil]]

{{FM:19_Rocks_Minerals_Soil}}

{{IND:19_Rocks_Minerals_Soil}}

**Content rules:**

{{RULES:19_Rocks_Minerals_Soil}}

---

## 6 | [[20_Weather_and_Climate]]

{{FM:20_Weather_and_Climate}}

{{IND:20_Weather_and_Climate}}

**Thin-topic patch (F10):** Add **weather forecasting** (ว3.2 ม.1/4-5): how the Thai Meteorological Department forecasts, reading a forecast, making a simple forecast from collected data.

**Content rules:**

{{RULES:20_Weather_and_Climate}}

---

## 7 | [[21_Solar_System_and_Astronomy]]

{{FM:21_Solar_System_and_Astronomy}}

{{IND:21_Solar_System_and_Astronomy}}

**Thin-topic patch (F10):** Add **using a star map** to find constellations and their rising and setting paths (ว3.1 ป.5/2).

**Content rules:**

{{RULES:21_Solar_System_and_Astronomy}}

---

## 8 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP11` → PASS
- [ ] Global gates G1–G8 met; section 1 rows match the official grade of each indicator (auditor spot-checks every note in this WP)
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## 9 | Hand-offs Expected

- none for the baseline (the mapping already points to these notes); list any cross-links you want added to notes you do not own

---

## 10 | Completion Report

_(Implementer fills this in.)_

## 11 | Audit Notes

_(Auditor only.)_
