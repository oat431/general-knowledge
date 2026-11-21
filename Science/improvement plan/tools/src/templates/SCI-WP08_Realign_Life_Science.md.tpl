---
type: work-package
id: SCI-WP08
title: "Fundamental realignment: Life Science (02–08)"
status: ready
priority: P1
closes: [F14, F10, F11]
depends: none
owner: ""
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP08: Fundamental realignment: Life Science (02–08)

> **Goal:** put every topic in the seven life-science notes (02–08) into the grade where the official 2560 indicators place it, cite the indicator codes, and patch the thin topics.
> **Closes:** F14 🔴 (grade placement) for these notes, F10 🟢 (1 thin topic patch), F11 · **Priority:** P1 · **Depends on:** none · **Size:** 7 note edits
> **Read first:** [[01_Science_Authoring_Spec]] §2 (section 1 rules) · [[00_Science_Improvement_Plan]] · audit §8.1 in [[knowledge_audit_20261122_science-standards]]

---

## 1 | Why

The audit sampled 7 Fundamental notes and found **all 7** place topics in the wrong school year (F14), e.g. Ohm's law at ม.1 instead of ม.3. A parent following the note would talk about the wrong topic for the child's year. Rebuilding section 1 from the official indicators fixes this and makes the note traceable.

## 2 | Scope (files you own)

{{FUND_TABLE:SCI-WP08}}

All are existing notes: **edit, do not recreate**. Keep sections 2 onward unless a grade mention there is now wrong.

## 3 | Method (per note)

1. Read the note's indicator table below (official Thai text).
2. Rewrite **"## 1 | Grade Band Breakdown"** in the new format ([[01_Science_Authoring_Spec]] §2): one row per grade that has indicators, with the code range in the **Indicators** column, Scope and Key Skills taken from what the indicators ask for. Grades with no indicators get the one-line "_No indicators…_" note in their band.
3. Search sections 3+ for grade mentions (`ป.`, `ม.`) and fix any that contradict the table.
4. Content the indicators do **not** ask for may stay in sections 3+, labelled "(enrichment)"; it must not appear as a grade row in section 1.
5. Add the frontmatter fields (`standards`, `updated`).
6. Apply the thin-topic patch if the note has one.
7. Run `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP08`.

---

## 4 | [[02_Living_Things]]

{{FM:02_Living_Things}}

{{IND:02_Living_Things}}

**Content rules:**

{{RULES:02_Living_Things}}

---

## 5 | [[03_Cells]]

{{FM:03_Cells}}

{{IND:03_Cells}}

**Content rules:**

{{RULES:03_Cells}}

---

## 6 | [[04_Human_Body_Systems]]

{{FM:04_Human_Body_Systems}}

{{IND:04_Human_Body_Systems}}

**Content rules:**

{{RULES:04_Human_Body_Systems}}

---

## 7 | [[05_Plants]]

{{FM:05_Plants}}

{{IND:05_Plants}}

**Content rules:**

{{RULES:05_Plants}}

---

## 8 | [[06_Animals]]

{{FM:06_Animals}}

{{IND:06_Animals}}

**Content rules:**

{{RULES:06_Animals}}

---

## 9 | [[07_Ecosystems]]

{{FM:07_Ecosystems}}

{{IND:07_Ecosystems}}

**Thin-topic patch (F10):** Add a subsection on **bioaccumulation and biomagnification** of toxins in food chains (ว1.1 ม.3/5): DDT, mercury, microplastics; a food-chain diagram showing rising concentration.

**Content rules:**

{{RULES:07_Ecosystems}}

---

## 10 | [[08_Heredity_and_Evolution]]

{{FM:08_Heredity_and_Evolution}}

{{IND:08_Heredity_and_Evolution}}

**Content rules:**

{{RULES:08_Heredity_and_Evolution}}

---

## 11 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP08` → PASS
- [ ] Global gates G1–G8 met; section 1 rows match the official grade of each indicator (auditor spot-checks every note in this WP)
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## 12 | Hand-offs Expected

- none for the baseline (the mapping already points to these notes); list any cross-links you want added to notes you do not own

---

## 13 | Completion Report

_(Implementer fills this in.)_

## 14 | Audit Notes

_(Auditor only.)_
