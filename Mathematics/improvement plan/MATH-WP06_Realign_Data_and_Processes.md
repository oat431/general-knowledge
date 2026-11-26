---
type: work-package
id: MATH-WP06
title: "Realign data, chance and processes (Fundamental 17–20)"
status: ready
priority: P1
closes: [F5,F6,F8]
depends: none
owner: ""
created: 2026-11-26
tags: [improvement-plan, mathematics, work-package]
---

# MATH-WP06: Realign data, chance and processes (Fundamental 17–20)

> **Goal:** put every topic in the four data, chance and process notes (17–20) into the grade where the official 2560 indicators place it, cite the indicator codes, and patch the thin topics.
> **Closes:** F6 🔴 (grade placement) for these notes, F8 (traceability), F5 (data displays) · **Priority:** P1 · **Depends on:** none · **Size:** 4 note edits
> **Read first:** [[01_Mathematics_Authoring_Spec]] §2 (section 1 rules) · [[00_Mathematics_Improvement_Plan]] · audit §8.1 in [[knowledge_audit_20261126_math-standards]]

---

## 1 | Why

The audit found at least 10 of the 20 Fundamental notes placing a topic in a grade the official indicators contradict (F6): sets at ม.1 instead of ม.4, probability from ป.4 instead of ม.3, negative numbers at ป.5 instead of ม.1. A parent following the note would talk about the wrong topic for the child's year. Rebuilding section 1 from the official indicators fixes this and makes every note traceable.

## 2 | Scope (files you own)

| Note | Grades with indicators | Ranges section 1 must cite | Content rules |
|---|---|---|---|
| [[17_Sets]] | none (support note) | [] | states the official ม.4 placement |
| [[18_Statistics_Data_Handling]] | ป.1, ป.2, ป.3, ป.4, ป.5, ป.6, ม.1, ม.2, ม.3 | ค3.1 ป.1/1, ค3.1 ป.2/1, ค3.1 ป.3/1-2, ค3.1 ป.4/1, ค3.1 ป.5/1-2, ค3.1 ป.6/1, ค3.1 ม.1/1, ค3.1 ม.2/1, ค3.1 ม.3/1 | dot plots (แผนภาพจุด); stem-and-leaf plots (แผนภาพต้น-ใบ); box plots (แผนภาพกล่อง); histograms (ฮิสโทแกรม) |
| [[19_Probability]] | ม.3 | ค3.2 ม.3/1 | random experiments (การทดลองสุ่ม) |
| [[20_Mathematical_Processes]] | none (support note) | [] | none |

All are existing notes: **edit, do not recreate**. Keep sections 2 onward unless a grade mention there is now wrong or the note's guidance below says otherwise.

## 3 | Method (per note)

1. Read the note's indicator table and the core-content callouts below (official Thai text).
2. Rewrite **"## 1 | Grade Band Breakdown"** in the new format ([[01_Mathematics_Authoring_Spec]] §2): one row per grade that has indicators, with the code range in the **Indicators** column and the row's first cell set to that grade (`| **ป.6** |`). Scope and Key Skills come from what the indicators ask for. Bands with no indicators get the one-line "_No indicators…_" note.
3. Search sections 3+ for grade mentions (`ป.`, `ม.`) and fix any that contradict the table.
4. Content the indicators do **not** ask for may stay in sections 3+, labelled "(enrichment)"; it must not appear as a grade row in section 1.
5. Add the frontmatter fields (`standards`, `updated`); fix `course_codes` to the grades that now have indicators (ค111–ค116 = ป.1–ป.6, ค211–ค213 = ม.1–ม.3; keep the existing value for support notes).
6. Apply the note-specific guidance and content rules.
7. Run `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP06`.

---

## 4 | [[17_Sets]]

```yaml
standards: []
```

_No core indicators are homed in this note._

**Guidance:** Sets have **no Fundamental indicator**: the official start is ม.4 (`ค1.1 ม.4/1`, home [[01_Sets_and_Logic]]). Rebuild section 1 so every band says so, and present the note as an early-start enrichment note for curious ม.1–ม.3 students.

**Content rules:**

- [ ] **states the official ม.4 placement**: at least 1 match(es) of `ม\.4`

---

## 5 | [[18_Statistics_Data_Handling]]

```yaml
standards: ["ค3.1 ป.1/1", "ค3.1 ป.2/1", "ค3.1 ป.3/1-2", "ค3.1 ป.4/1", "ค3.1 ป.5/1-2", "ค3.1 ป.6/1", "ค3.1 ม.1/1", "ค3.1 ม.2/1", "ค3.1 ม.3/1"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค3.1 ป.1/1` | ใช้ข้อมูลจากแผนภูมิรูปภาพในการหาคำตอบของโจทย์ปัญหา เมื่อกำหนดรูป ๑ รูปแทน ๑ หน่วย |
| `ค3.1 ป.2/1` | ใช้ข้อมูลจากแผนภูมิรูปภาพในการหาคำตอบของโจทย์ปัญหาเมื่อกำหนดรูป ๑ รูปแทน ๒ หน่วย ๕ หน่วย หรือ ๑๐ หน่วย |
| `ค3.1 ป.3/1` | เขียนแผนภูมิรูปภาพ และใช้ข้อมูลจากแผนภูมิรูปภาพในการหาคำตอบของโจทย์ปัญหา |
| `ค3.1 ป.3/2` | เขียนตารางทางเดียวจากข้อมูลที่เป็น จำนวนนับ และใช้ข้อมูลจากตารางทางเดียวในการหาคำตอบของโจทย์ปัญหา |
| `ค3.1 ป.4/1` | ใช้ข้อมูลจากแผนภูมิแท่ง ตารางสองทาง ในการหาคำตอบของโจทย์ปัญหา |
| `ค3.1 ป.5/1` | ใช้ข้อมูลจากกราฟเส้นในการหาคำตอบ ของโจทย์ปัญหา |
| `ค3.1 ป.5/2` | เขียนแผนภูมิแท่งจากข้อมูลที่เป็นจำนวนนับ |
| `ค3.1 ป.6/1` | ใช้ข้อมูลจากแผนภูมิรูปวงกลมในการหาคำตอบของโจทย์ปัญหา |
| `ค3.1 ม.1/1` | เข้าใจและใช้ความรู้ทางสถิติในการนำเสนอ ข้อมูลและแปลความหมายข้อมูล รวมทั้ง นำสถิติไปใช้ในชีวิตจริงโดยใช้เทคโนโลยีที่เหมาะสม |
| `ค3.1 ม.2/1` | เข้าใจและใช้ความรู้ทางสถิติในการนำเสนอข้อมูลและวิเคราะห์ข้อมูลจากแผนภาพจุด แผนภาพต้น - ใบ ฮิสโทแกรม และค่ากลางของข้อมูล และแปลความหมาย ผลลัพธ์ รวมทั้งนำสถิติไปใช้ในชีวิตจริงโดยใช้เทคโนโลยีที่เหมาะสม |
| `ค3.1 ม.3/1` | เข้าใจและใช้ความรู้ทางสถิติในการนำเสนอและวิเคราะห์ข้อมูลจากแผนภาพกล่อง และแปลความหมายผลลัพธ์รวมทั้งนำสถิติ ไปใช้ในชีวิตจริงโดยใช้เทคโนโลยีที่เหมาะสม |

**Guidance:** Add **dot plots, stem-and-leaf plots and histograms with measures of centre (ม.2)** and **box plots with quartiles (ม.3)** (`ค3.1 ม.2/1`, `ค3.1 ม.3/1`), each with a small worked data set. Correct the primary rows: pictographs ป.1–ป.3, one-way tables ป.3, bar graphs and two-way tables ป.4 (read) and ป.5 (draw), line graphs ป.5, pie charts ป.6.

**Content rules:**

- [ ] **dot plots (แผนภาพจุด)**: at least 2 match(es) of `แผนภาพจุด|dot plot`
- [ ] **stem-and-leaf plots (แผนภาพต้น-ใบ)**: at least 2 match(es) of `ต้น\s*-\s*ใบ|stem[- ]and[- ]leaf`
- [ ] **box plots (แผนภาพกล่อง)**: at least 2 match(es) of `แผนภาพกล่อง|box plot`
- [ ] **histograms (ฮิสโทแกรม)**: at least 2 match(es) of `ฮิสโทแกรม|histogram`

---

## 6 | [[19_Probability]]

```yaml
standards: ["ค3.2 ม.3/1"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค3.2 ม.3/1` | เข้าใจเกี่ยวกับการทดลองสุ่มและนำผลที่ได้ไปหาความน่าจะเป็นของเหตุการณ์ |

**Guidance:** Section 1 must show **ม.3 only** (`ค3.2 ม.3/1`: random experiments and the probability of an event). Chance vocabulary and simple experiments now shown at ป.4–ม.2 stay as "(enrichment)". Conditional probability is not in the core: label it enrichment and point to [[17_Probability]] (ม.4–ม.5).

**Content rules:**

- [ ] **random experiments (การทดลองสุ่ม)**: at least 2 match(es) of `การทดลองสุ่ม|random experiment`

---

## 7 | [[20_Mathematical_Processes]]

```yaml
standards: []
```

_No core indicators are homed in this note._

**Guidance:** This is a **support note** for the five mathematical skills and processes (ทักษะและกระบวนการทางคณิตศาสตร์: problem solving, communication, connections, reasoning, creative thinking), which have no indicators. Keep `standards: []`; make section 1 a grade-band summary that does not contradict other notes, and name the five official skills with their Thai names.

**Content rules:**

_No content rules beyond the global gates._

---

## 8 | Official Core Content for These Notes

The official core-content lists (สาระการเรียนรู้แกนกลาง) for every grade cell homed in this WP, once each. A cell's list covers the whole standard at that grade, so it may include topics owned by other notes.

> [!note]- Core content for ค3.1 ป.1 (สาระการเรียนรู้แกนกลาง)
> **การนำเสนอข้อมูล**
> - การอ่านแผนภูมิรูปภาพ

> [!note]- Core content for ค3.1 ป.2 (สาระการเรียนรู้แกนกลาง)
> **การนำเสนอข้อมูล**
> - การอ่านแผนภูมิรูปภาพ

> [!note]- Core content for ค3.1 ป.3 (สาระการเรียนรู้แกนกลาง)
> **การเก็บรวบรวมข้อมูลและการนำเสนอข้อมูล**
> - การเก็บรวบรวมข้อมูลและจำแนกข้อมูล
> - การอ่านและการเขียนแผนภูมิรูปภาพ
> - การอ่านและการเขียนตารางทางเดียว (one - way table)

> [!note]- Core content for ค3.1 ป.4 (สาระการเรียนรู้แกนกลาง)
> **การนำเสนอข้อมูล**
> - การอ่านและการเขียนแผนภูมิแท่ง (ไม่รวมการย่นระยะ)
> - การอ่านตารางสองทาง (two - way table)

> [!note]- Core content for ค3.1 ป.5 (สาระการเรียนรู้แกนกลาง)
> **การนำเสนอข้อมูล**
> - การอ่านกราฟเส้น
> - การอ่านและการเขียนแผนภูมิแท่ง

> [!note]- Core content for ค3.1 ป.6 (สาระการเรียนรู้แกนกลาง)
> **การนำเสนอข้อมูล**
> - การอ่านแผนภูมิรูปวงกลม

> [!note]- Core content for ค3.1 ม.1 (สาระการเรียนรู้แกนกลาง)
> **สถิติ**
> - การตั้งคำถามทางสถิติ
> - การเก็บรวบรวมข้อมูล
> - การนำเสนอข้อมูล o แผนภูมิรูปภาพ o แผนภูมิแท่ง o กราฟเส้น o แผนภูมิรูปวงกลม
> - การแปลความหมายข้อมูล
> - การนำสถิติไปใช้ในชีวิตจริง
> **สถิติ**

> [!note]- Core content for ค3.1 ม.2 (สาระการเรียนรู้แกนกลาง)
> - การนำเสนอและวิเคราะห์ข้อมูล o แผนภาพจุด o แผนภาพต้น - ใบ o ฮิสโทแกรม o ค่ากลางของข้อมูล
> - การแปลความหมายผลลัพธ์
> - การนำสถิติไปใช้ในชีวิตจริง
> **สถิติ**

> [!note]- Core content for ค3.1 ม.3 (สาระการเรียนรู้แกนกลาง)
> - ข้อมูลและการวิเคราะห์ข้อมูล o แผนภาพกล่อง
> - การแปลความหมายผลลัพธ์
> - การนำสถิติไปใช้ในชีวิตจริง

> [!note]- Core content for ค3.2 ม.3 (สาระการเรียนรู้แกนกลาง)
> **ความน่าจะเป็น**
> - เหตุการณ์จากการทดลองสุ่ม
> - ความน่าจะเป็น
> - การนำความรู้เกี่ยวกับความน่าจะเป็น ไปใช้ในชีวิตจริง

---

## 9 | Acceptance Criteria

- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP06` → PASS (the checker fails any code placed in another grade's row)
- [ ] Global gates G1–G8 met; the auditor spot-checks every note's section 1 against the indicator tables above
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## 10 | Hand-offs Expected

- none for the baseline (MATH-WP08 updates the map after the new notes exist); list any cross-links you want added to notes you do not own

---

## 11 | Completion Report

_(Implementer fills this in. Format: [[01_Mathematics_Authoring_Spec]] §8.)_

## 12 | Audit Notes

_(Auditor only.)_
