---
type: work-package
id: SCI-WP06
title: "Earth: Geologic Resources and Maps"
status: audited
priority: P2
closes: [F8, F11]
depends: none
owner: "edu-agent/WP06"
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP06: Earth: Geologic Resources and Maps (ทรัพยากรธรณีและแผนที่)

> **Goal:** create the ม.4 note on petroleum, coal, and reading topographic and geologic maps.
> **Closes:** F8 🟡 · **Priority:** P2 · **Depends on:** none · **Size:** 1 new note (7–12 KB)
> **Read first:** [[01_Science_Authoring_Spec]] · [[01_Minerals_and_Rocks]] · [[05_Earth_History]] · [[10_Climate_Change_and_Environment]]

---

## 1 | Why

0 hits for topographic map, contour line or geologic map; petroleum only in passing (F8). In 2560 the petroleum topic was moved from chemistry into this earth-science group.

## 2 | Scope

| File | Action |
|---|---|
| `Science/Advance/Earth Science/12_Geologic_Resources_and_Maps.md` | **Create** |

## 3 | Official Outcomes to Cover

This note owns outcomes **10–12**; 8–9 (minerals and rocks as resources) are in [[01_Minerals_and_Rocks]]: summarize and link, do not duplicate.

| Code | Official learning outcome (ผลการเรียนรู้) |
|---|---|
| `โลก ม.4 G1/8` | ตรวจสอบ และระบุชนิดแร่ รวมทั้งวิเคราะห์สมบัติและนำเสนอการใช้ประโยชน์จากทรัพยากรแร่ที่เหมาะสม |
| `โลก ม.4 G1/9` | ตรวจสอบ จำแนกประเภท และระบุชื่อหินรวมทั้งวิเคราะห์สมบัติและนำเสนอการใช้ประโยชน์ของทรัพยากรหินที่เหมาะสม |
| `โลก ม.4 G1/10` | อธิบายกระบวนการเกิด และการสำรวจแหล่งปิโตรเลียมและถ่านหิน โดยใช้ข้อมูลทางธรณีวิทยา |
| `โลก ม.4 G1/11` | อธิบายสมบัติของผลิตภัณฑ์ที่ได้จากปิโตรเลียมและถ่านหิน พร้อมนำเสนอการใช้ประโยชน์อย่างเหมาะสม |
| `โลก ม.4 G1/12` | อ่านและแปลความหมายจากแผนที่ภูมิประเทศและแผนที่ธรณีวิทยาของพื้นที่ ที่กำหนดพร้อมทั้งอธิบายและยกตัวอย่าง การนำไปใช้ประโยชน์ |

## 4 | Deliverable

**Title:** `# Geologic Resources and Maps: ทรัพยากรธรณีและแผนที่`

```yaml
standards: []
outcomes: ["โลก ม.4 G1"]
course_codes: ["ว341"]
```

| # | Section | Must cover |
|---|---|---|
| 1 | Course Coverage | `### ม.4 (ว341)` |
| 2 | Key Terminology | ปิโตรเลียม, ถ่านหิน, หินต้นกำเนิด, หินกักเก็บ, หินปิดกั้น, แผนที่ภูมิประเทศ, เส้นชั้นความสูง, แผนที่ธรณีวิทยา, มาตราส่วน |
| 3 | How Petroleum and Coal Form | source, reservoir and cap rocks; traps; coal ranks (peat → lignite → bituminous → anthracite) |
| 4 | Exploring for Them | geologic surveys, seismic reflection, drilling; Thai examples (Gulf of Thailand gas fields, Mae Moh lignite) |
| 5 | Products and Wise Use | fractional distillation products and their properties; coal uses; environmental costs; link to energy transition |
| 6 | Topographic Maps | scale, contour lines and interval, reading slope and landforms, profiles |
| 7 | Geologic Maps | rock units, symbols, strike and dip at an introductory level, reading a cross-section; uses in engineering, hazards and resources |
| 8 | Common Problem Types | at least 3 (map-scale distance, slope from contours, ordering rock units from a map) |
| 9 | Cross-Links | the Read First notes, plus [[02_Plate_Tectonics]], [[20_Industrial_and_Applied_Chemistry]] |

- [ ] **petroleum formation**: at least 3 match(es) of `ปิโตรเลียม|petroleum`
- [ ] **coal**: at least 2 match(es) of `ถ่านหิน|coal`
- [ ] **exploration methods**: at least 2 match(es) of `สำรวจ|exploration|seismic|คลื่นไหวสะเทือน`
- [ ] **petroleum products**: at least 1 match(es) of `กลั่นลำดับส่วน|fractional distillation|ผลิตภัณฑ์`
- [ ] **Thai sources**: at least 1 match(es) of `อ่าวไทย|Gulf of Thailand|แม่เมาะ|Mae Moh`
- [ ] **topographic map**: at least 2 match(es) of `แผนที่ภูมิประเทศ|topographic`
- [ ] **contour lines**: at least 2 match(es) of `เส้นชั้นความสูง|contour`
- [ ] **geologic map**: at least 2 match(es) of `แผนที่ธรณีวิทยา|geologic(al)? map`
- [ ] **map scale**: at least 1 match(es) of `มาตราส่วน|scale`

## 5 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP06` → PASS
- [ ] Global gates G1–G8 met

## 6 | Hand-offs Expected (for SCI-WP13)

- `04_Earth Science - Overview` and `Science - Overview` (Earth group 1): add this note
- `body-of-knowledge/Science/Earth Science/02_Astronomy_and_Environment - Overview.md`: re-point `[[Natural Resources]]` to this note

---

## 7 | Completion Report

- **Owner:** edu-agent/WP06
- **Date:** 2026-11-25
- **Files created:** `Science/Advance/Earth Science/12_Geologic_Resources_and_Maps.md`
- **Files edited:** `Science/improvement plan/SCI-WP06_Geologic_Resources_and_Maps.md` (status, owner and this report only)
- **Checker:** `--wp SCI-WP06` → PASS (12 pass, 0 warn, 0 fail)
- **Mermaid parsed:** yes (mermaid 11 + jsdom under Node 24; 1 block, OK)
- **Hand-offs:** SCI-WP13 to add `[[12_Geologic_Resources_and_Maps]]` to `body-of-knowledge/Science/04_Earth Science - Overview.md` and `body-of-knowledge/Science/Science - Overview.md`; re-point `[[Natural Resources]]` in `body-of-knowledge/Science/Earth Science/02_Astronomy_and_Environment - Overview.md` to this note.
- **Open questions:** none.

## 8 | Audit Notes

**Audited 2026-11-25.** Checker PASS, 0 fail; gates G1-G8 verified. See [[knowledge_audit_20261125_science-standards-reaudit]] for the closure table and per-package verdict.
