---
type: work-package
id: SCI-WP09
title: "Fundamental realignment: Chemistry (09–12)"
status: ready
priority: P1
closes: [F14, F10, F11]
depends: none
owner: ""
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP09: Fundamental realignment: Chemistry (09–12)

> **Goal:** put every topic in the four chemistry notes (09–12) into the grade where the official 2560 indicators place it, cite the indicator codes, and patch the thin topics.
> **Closes:** F14 🔴 (grade placement) for these notes, F10 🟢 (1 thin topic patch), F11 · **Priority:** P1 · **Depends on:** none · **Size:** 4 note edits
> **Read first:** [[01_Science_Authoring_Spec]] §2 (section 1 rules) · [[00_Science_Improvement_Plan]] · audit §8.1 in [[knowledge_audit_20261122_science-standards]]

---

## 1 | Why

The audit sampled 7 Fundamental notes and found **all 7** place topics in the wrong school year (F14), e.g. Ohm's law at ม.1 instead of ม.3. A parent following the note would talk about the wrong topic for the child's year. Rebuilding section 1 from the official indicators fixes this and makes the note traceable.

## 2 | Scope (files you own)

{{FUND_TABLE:SCI-WP09}}

All are existing notes: **edit, do not recreate**. Keep sections 2 onward unless a grade mention there is now wrong.

## 3 | Method (per note)

1. Read the note's indicator table below (official Thai text).
2. Rewrite **"## 1 | Grade Band Breakdown"** in the new format ([[01_Science_Authoring_Spec]] §2): one row per grade that has indicators, with the code range in the **Indicators** column, Scope and Key Skills taken from what the indicators ask for. Grades with no indicators get the one-line "_No indicators…_" note in their band.
3. Search sections 3+ for grade mentions (`ป.`, `ม.`) and fix any that contradict the table.
4. Content the indicators do **not** ask for may stay in sections 3+, labelled "(enrichment)"; it must not appear as a grade row in section 1.
5. Add the frontmatter fields (`standards`, `updated`).
6. Apply the thin-topic patch if the note has one.
7. Run `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP09`.

---

## 4 | [[09_Matter_and_Properties]]

{{FM:09_Matter_and_Properties}}

{{IND:09_Matter_and_Properties}}

**Thin-topic patch (F10):** Add a section **Materials: Polymers, Ceramics and Composites** (ว2.1 ม.3/1-2): physical properties, everyday uses, choosing and saving materials.

**Content rules:**

{{RULES:09_Matter_and_Properties}}

---

## 5 | [[10_Atoms_Elements_and_Compounds]]

{{FM:10_Atoms_Elements_and_Compounds}}

{{IND:10_Atoms_Elements_and_Compounds}}

**Content rules:**

{{RULES:10_Atoms_Elements_and_Compounds}}

---

## 6 | [[11_Chemical_Reactions]]

{{FM:11_Chemical_Reactions}}

{{IND:11_Chemical_Reactions}}

**Content rules:**

{{RULES:11_Chemical_Reactions}}

---

## 7 | [[12_Acids_Bases_and_Salts]]

{{FM:12_Acids_Bases_and_Salts}}

{{IND:12_Acids_Bases_and_Salts}}

**Content rules:**

{{RULES:12_Acids_Bases_and_Salts}}

---

## 8 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP09` → PASS
- [ ] Global gates G1–G8 met; section 1 rows match the official grade of each indicator (auditor spot-checks every note in this WP)
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## 9 | Hand-offs Expected

- none for the baseline (the mapping already points to these notes); list any cross-links you want added to notes you do not own

---

## 10 | Completion Report

_(Implementer fills this in.)_

## 11 | Audit Notes

_(Auditor only.)_
