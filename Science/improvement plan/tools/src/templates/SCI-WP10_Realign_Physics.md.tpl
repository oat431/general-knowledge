---
type: work-package
id: SCI-WP10
title: "Fundamental realignment: Physics (13–18)"
status: ready
priority: P1
closes: [F14, F10, F11]
depends: none
owner: ""
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP10: Fundamental realignment: Physics (13–18)

> **Goal:** put every topic in the six physics notes (13–18) into the grade where the official 2560 indicators place it, cite the indicator codes, and patch the thin topics.
> **Closes:** F14 🔴 (grade placement) for these notes, F10 🟢 (3 thin topic patches), F11 · **Priority:** P1 · **Depends on:** none · **Size:** 6 note edits
> **Read first:** [[01_Science_Authoring_Spec]] §2 (section 1 rules) · [[00_Science_Improvement_Plan]] · audit §8.1 in [[knowledge_audit_20261122_science-standards]]

---

## 1 | Why

The audit sampled 7 Fundamental notes and found **all 7** place topics in the wrong school year (F14), e.g. Ohm's law at ม.1 instead of ม.3. A parent following the note would talk about the wrong topic for the child's year. Rebuilding section 1 from the official indicators fixes this and makes the note traceable.

## 2 | Scope (files you own)

{{FUND_TABLE:SCI-WP10}}

All are existing notes: **edit, do not recreate**. Keep sections 2 onward unless a grade mention there is now wrong.

## 3 | Method (per note)

1. Read the note's indicator table below (official Thai text).
2. Rewrite **"## 1 | Grade Band Breakdown"** in the new format ([[01_Science_Authoring_Spec]] §2): one row per grade that has indicators, with the code range in the **Indicators** column, Scope and Key Skills taken from what the indicators ask for. Grades with no indicators get the one-line "_No indicators…_" note in their band.
3. Search sections 3+ for grade mentions (`ป.`, `ม.`) and fix any that contradict the table.
4. Content the indicators do **not** ask for may stay in sections 3+, labelled "(enrichment)"; it must not appear as a grade row in section 1.
5. Add the frontmatter fields (`standards`, `updated`).
6. Apply the thin-topic patch if the note has one.
7. Run `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP10`.

---

## 4 | [[13_Forces_and_Motion]]

{{FM:13_Forces_and_Motion}}

{{IND:13_Forces_and_Motion}}

**Thin-topic patch (F10):** Make sure ม.2 covers **liquid pressure, buoyancy and sinking/floating, static vs kinetic friction, and the moment of a force** (ว2.2 ม.2/3-10), each with a force diagram.

**Content rules:**

{{RULES:13_Forces_and_Motion}}

---

## 5 | [[14_Energy]]

{{FM:14_Energy}}

{{IND:14_Energy}}

**Content rules:**

{{RULES:14_Energy}}

---

## 6 | [[15_Heat_and_Temperature]]

{{FM:15_Heat_and_Temperature}}

{{IND:15_Heat_and_Temperature}}

**Content rules:**

{{RULES:15_Heat_and_Temperature}}

---

## 7 | [[16_Light]]

{{FM:16_Light}}

{{IND:16_Light}}

**Thin-topic patch (F10):** Add **shadows: umbra and penumbra** with a ray diagram (ว2.3 ป.6/7-8), and **illuminance and eye health** with lux values for reading, measuring with a light meter (ว2.3 ม.3/19-21).

**Content rules:**

{{RULES:16_Light}}

---

## 8 | [[17_Sound]]

{{FM:17_Sound}}

{{IND:17_Sound}}

**Content rules:**

{{RULES:17_Sound}}

---

## 9 | [[18_Electricity_and_Magnetism]]

{{FM:18_Electricity_and_Magnetism}}

{{IND:18_Electricity_and_Magnetism}}

**Thin-topic patch (F10):** Add **simple electronic components** (resistor, diode, LED, transistor, capacitor) and how to connect them in a circuit (ว2.3 ม.3/6-7); keep the electrical energy cost calculation $W = Pt$ (ว2.3 ม.3/8).

**Content rules:**

{{RULES:18_Electricity_and_Magnetism}}

---

## 10 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP10` → PASS
- [ ] Global gates G1–G8 met; section 1 rows match the official grade of each indicator (auditor spot-checks every note in this WP)
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## 11 | Hand-offs Expected

- none for the baseline (the mapping already points to these notes); list any cross-links you want added to notes you do not own

---

## 12 | Completion Report

_(Implementer fills this in.)_

## 13 | Audit Notes

_(Auditor only.)_
