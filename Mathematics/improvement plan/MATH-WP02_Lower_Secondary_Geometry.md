---
type: work-package
id: MATH-WP02
title: "Lower-secondary geometry: four new notes"
status: ready
priority: P1
closes: [F2, F8]
depends: none
owner: ""
created: 2026-11-26
tags: [improvement-plan, mathematics, work-package]
---

# MATH-WP02: Lower-Secondary Geometry (เรขาคณิต ม.1–ม.3)

> **Goal:** cover the ม.1–ม.3 geometry indicators the vault lacks: constructions, transformations, similarity with trigonometric ratios, and circle theorems. Four new notes, 6 indicators.
> **Closes:** F2 🔴 (with the cross-sections patch in MATH-WP05), F8 for these notes · **Priority:** P1 · **Depends on:** none · **Size:** 4 new notes (7–14 KB each)
> **Read first:** [[01_Mathematics_Authoring_Spec]] (Fundamental template) · [[00_Mathematics_Improvement_Plan]]

---

## 1 | Why

The audit found 0 hits for circle theorems, 1 passing hit for transformations, 2 hits for compass-and-straightedge construction and 0 for dynamic geometry software, although the official indicators name The Geometer's Sketchpad and other dynamic geometry programs explicitly (audit F2). Trigonometric ratios exist only in [[07_Trigonometric_Functions]], written for ม.4+.

## 2 | Scope (files you own)

| File | Action | Indicators |
|---|---|---|
| `Mathematics/Fundamental/26_Geometric_Constructions.md` | **Create** | `ค2.2 ม.1/1`, `ค2.2 ม.2/1` |
| `Mathematics/Fundamental/27_Geometric_Transformations.md` | **Create** | `ค2.2 ม.2/3` |
| `Mathematics/Fundamental/28_Similarity_and_Trigonometric_Ratios.md` | **Create** | `ค2.2 ม.3/1-2` |
| `Mathematics/Fundamental/29_Circle_Theorems.md` | **Create** | `ค2.2 ม.3/3` |

Out of scope: [[12_Geometry_Shapes]] (MATH-WP05 owns it; it keeps parallel lines, congruence, Pythagoras and gains cross-sections), Advance notes, baseline files.

## 3 | Read First

[[12_Geometry_Shapes]] · [[14_Area_and_Perimeter]] · [[16_Coordinate_Plane]] · [[09_Ratios_and_Proportions]] · [[07_Trigonometric_Functions]] · [[12_Analytic_Geometry]]

---

## 4 | Deliverable A: `26_Geometric_Constructions`

**Title:** `# Geometric Constructions: การสร้างทางเรขาคณิต`

```yaml
standards: ["ค2.2 ม.1/1", "ค2.2 ม.2/1"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค2.2 ม.1/1` | ใช้ความรู้ทางเรขาคณิตและเครื่องมือ เช่น วงเวียนและสันตรง รวมทั้งโปรแกรม The Geometer’s Sketchpad หรือ โปรแกรมเรขาคณิตพลวัตอื่น ๆ เพื่อสร้าง รูปเรขาคณิต ตลอดจนนำความรู้เกี่ยวกับ การสร้างนี้ไปประยุกต์ใช้ในการแก้ปัญหา ในชีวิตจริง |
| `ค2.2 ม.2/1` | ใช้ความรู้ทางเรขาคณิตและเครื่องมือ เช่น วงเวียนและสันตรง รวมทั้งโปรแกรม The Geometer’s Sketchpad หรือ โปรแกรมเรขาคณิตพลวัตอื่น ๆ เพื่อสร้าง รูปเรขาคณิต ตลอดจนนำความรู้เกี่ยวกับ การสร้างนี้ไปประยุกต์ใช้ในการแก้ปัญหา ในชีวิตจริง |

> [!note]- Core content for ค2.2 ม.1 (สาระการเรียนรู้แกนกลาง)
> - การสร้างพื้นฐานทางเรขาคณิต
> - การสร้างรูปเรขาคณิตสองมิติ โดยใช้ การสร้างพื้นฐานทางเรขาคณิต
> - การนำความรู้เกี่ยวกับการสร้างพื้นฐาน ทางเรขาคณิตไปใช้ในชีวิตจริง
> **มิติสัมพันธ์ของรูปเรขาคณิต**
> - หน้าตัดของรูปเรขาคณิตสามมิติ
> - ภาพที่ได้จากการมองด้านหน้า ด้านข้าง ด้านบนของรูปเรขาคณิตสามมิติ ที่ประกอบขึ้นจากลูกบาศก์

> [!note]- Core content for ค2.2 ม.2 (สาระการเรียนรู้แกนกลาง)
> **การสร้างทางเรขาคณิต**
> - การนำความรู้เกี่ยวกับการสร้าง ทางเรขาคณิตไปใช้ในชีวิตจริง
> **เส้นขนาน**
> - สมบัติเกี่ยวกับเส้นขนานและรูปสามเหลี่ยม
> **การแปลงทางเรขาคณิต**
> - การเลื่อนขนาน
> - การสะท้อน
> - การหมุน
> - การนำความรู้เกี่ยวกับการแปลง ทางเรขาคณิตไปใช้ในการแก้ปัญหา
> **ความเท่ากันทุกประการ**
> - ความเท่ากันทุกประการของรูปสามเหลี่ยม
> - การนำความรู้เกี่ยวกับความเท่ากัน ทุกประการไปใช้ในการแก้ปัญหา
> **ทฤษฎีบทพีทาโกรัส**
> - ทฤษฎีบทพีทาโกรัสและบทกลับ
> - การนำความรู้เกี่ยวกับทฤษฎีบทพีทาโกรัส และบทกลับไปใช้ในชีวิตจริง

| # | Section | Must cover |
|---|---|---|
| 3 | Tools | compass (วงเวียน) and straightedge (สันตรง): what each may do; why a ruler's markings are not used |
| 4 | The Basic Constructions (ม.1) | copy a segment and an angle; bisect a segment and an angle; perpendicular from a point on and off a line; one mermaid flowchart of the steps for one construction |
| 5 | Building Shapes from Basic Constructions (ม.1–ม.2) | triangles from given parts, parallel lines, special angles (60°, 30°, 45°, 90°) |
| 6 | Dynamic Geometry Software | GeoGebra (free) and The Geometer's Sketchpad, named in the indicator; how dragging tests a construction |
| 7 | Applying Constructions | real-life uses: tiling, design, locating a point equidistant from two villages |
| 8 | Real-World Examples, Cross-Links | |

- [ ] **compass (วงเวียน)**: at least 4 match(es) of `วงเวียน|compass`
- [ ] **straightedge (สันตรง)**: at least 3 match(es) of `สันตรง|straightedge`
- [ ] **dynamic geometry software**: at least 2 match(es) of `GeoGebra|Sketchpad|เรขาคณิตพลวัต|dynamic geometry`
- [ ] **bisectors (แบ่งครึ่ง)**: at least 3 match(es) of `แบ่งครึ่ง|bisect`
- [ ] **perpendiculars (ตั้งฉาก)**: at least 3 match(es) of `ตั้งฉาก|perpendicular`
- [ ] **construction steps as a mermaid flowchart**: at least 1 match(es) of ````mermaid`

---

## 5 | Deliverable B: `27_Geometric_Transformations`

**Title:** `# Geometric Transformations: การแปลงทางเรขาคณิต`

```yaml
standards: ["ค2.2 ม.2/3"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค2.2 ม.2/3` | เข้าใจและใช้ความรู้เกี่ยวกับการแปลงทางเรขาคณิตในการแก้ปัญหาคณิตศาสตร์ และปัญหาในชีวิตจริง |

> [!note]- Core content for ค2.2 ม.2 (สาระการเรียนรู้แกนกลาง)
> **การสร้างทางเรขาคณิต**
> - การนำความรู้เกี่ยวกับการสร้าง ทางเรขาคณิตไปใช้ในชีวิตจริง
> **เส้นขนาน**
> - สมบัติเกี่ยวกับเส้นขนานและรูปสามเหลี่ยม
> **การแปลงทางเรขาคณิต**
> - การเลื่อนขนาน
> - การสะท้อน
> - การหมุน
> - การนำความรู้เกี่ยวกับการแปลง ทางเรขาคณิตไปใช้ในการแก้ปัญหา
> **ความเท่ากันทุกประการ**
> - ความเท่ากันทุกประการของรูปสามเหลี่ยม
> - การนำความรู้เกี่ยวกับความเท่ากัน ทุกประการไปใช้ในการแก้ปัญหา
> **ทฤษฎีบทพีทาโกรัส**
> - ทฤษฎีบทพีทาโกรัสและบทกลับ
> - การนำความรู้เกี่ยวกับทฤษฎีบทพีทาโกรัส และบทกลับไปใช้ในชีวิตจริง

| # | Section | Must cover |
|---|---|---|
| 3 | Translation (การเลื่อนขนาน) | vectors as arrows; coordinate rule $(x, y) \to (x + a, y + b)$ |
| 4 | Reflection (การสะท้อน) | line of reflection; reflections in the x-axis, y-axis and lines parallel to them, with coordinate rules |
| 5 | Rotation (การหมุน) | centre, angle, direction; 90°, 180°, 270° about the origin with coordinate rules |
| 6 | What Stays the Same | lengths, angles and shape preserved; link to congruence in [[12_Geometry_Shapes]] |
| 7 | Common Problem Types | at least 3 `### Type N:` with coordinates |
| 8 | Real-World Examples, Cross-Links | Thai patterns (ลายไทย), tiles, logos |

- [ ] **translation (การเลื่อนขนาน)**: at least 3 match(es) of `เลื่อนขนาน|translation`
- [ ] **reflection (การสะท้อน)**: at least 3 match(es) of `สะท้อน|reflection`
- [ ] **rotation (การหมุน)**: at least 3 match(es) of `การหมุน|rotation`
- [ ] **coordinate rules**: at least 3 match(es) of `\(x,\s*y\)|พิกัด|coordinate`
- [ ] **worked problem types**: at least 3 match(es) of `^###\s*Type\s+\d`

---

## 6 | Deliverable C: `28_Similarity_and_Trigonometric_Ratios`

**Title:** `# Similarity and Trigonometric Ratios: ความคล้ายและอัตราส่วนตรีโกณมิติ`

```yaml
standards: ["ค2.2 ม.3/1-2"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค2.2 ม.3/1` | เข้าใจและใช้สมบัติของรูปสามเหลี่ยมที่คล้ายกันในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง |
| `ค2.2 ม.3/2` | เข้าใจและใช้ความรู้เกี่ยวกับอัตราส่วน ตรีโกณมิติในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง |

> [!note]- Core content for ค2.2 ม.3 (สาระการเรียนรู้แกนกลาง)
> **ความคล้าย**
> - รูปสามเหลี่ยมที่คล้ายกัน
> - การนำความรู้เกี่ยวกับความคล้ายไปใช้ ในการแก้ปัญหา
> **อัตราส่วนตรีโกณมิติ**
> - อัตราส่วนตรีโกณมิติ
> - การนำค่าอัตราส่วนตรีโกณมิติของมุม ๓๐ องศา ๔๕ องศา และ ๖๐ องศา ไปใช้ในการแก้ปัญหา
> **วงกลม**
> - วงกลม คอร์ด และเส้นสัมผัส
> - ทฤษฎีบทเกี่ยวกับวงกลม

| # | Section | Must cover |
|---|---|---|
| 3 | Similar Figures | equal angles, proportional sides; similar triangles (AA); scale factor; link [[09_Ratios_and_Proportions]] |
| 4 | Using Similarity | shadows and heights, maps |
| 5 | Trigonometric Ratios | sine, cosine, tangent as ratios in a right triangle; why similarity makes them depend only on the angle |
| 6 | Special Angles | exact values for 30°, 45°, 60° in a table, from the 30-60-90 and 45-45-90 triangles |
| 7 | Angles of Elevation and Depression (มุมเงย, มุมก้ม) | height and distance problems |
| 8 | Common Problem Types | at least 3 `### Type N:` |
| 9 | Real-World Examples, Cross-Links | link [[07_Trigonometric_Functions]] as the ม.5 continuation |

- [ ] **similar triangles (รูปสามเหลี่ยมที่คล้ายกัน)**: at least 5 match(es) of `คล้าย|similar`
- [ ] **sine**: at least 3 match(es) of `\\sin|ไซน์`
- [ ] **cosine**: at least 3 match(es) of `\\cos|โคไซน์`
- [ ] **tangent**: at least 3 match(es) of `\\tan|แทนเจนต์`
- [ ] **special angles 30, 45, 60**: at least 3 match(es) of `30\^\\circ|45\^\\circ|60\^\\circ|30°|45°|60°`
- [ ] **angles of elevation and depression**: at least 2 match(es) of `มุมเงย|มุมก้ม|angle of elevation|angle of depression`
- [ ] **worked problem types**: at least 3 match(es) of `^###\s*Type\s+\d`

---

## 7 | Deliverable D: `29_Circle_Theorems`

**Title:** `# Circle Theorems: ทฤษฎีบทเกี่ยวกับวงกลม`

```yaml
standards: ["ค2.2 ม.3/3"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค2.2 ม.3/3` | เข้าใจและใช้ทฤษฎีบทเกี่ยวกับวงกลมในการแก้ปัญหาคณิตศาสตร์ |

> [!note]- Core content for ค2.2 ม.3 (สาระการเรียนรู้แกนกลาง)
> **ความคล้าย**
> - รูปสามเหลี่ยมที่คล้ายกัน
> - การนำความรู้เกี่ยวกับความคล้ายไปใช้ ในการแก้ปัญหา
> **อัตราส่วนตรีโกณมิติ**
> - อัตราส่วนตรีโกณมิติ
> - การนำค่าอัตราส่วนตรีโกณมิติของมุม ๓๐ องศา ๔๕ องศา และ ๖๐ องศา ไปใช้ในการแก้ปัญหา
> **วงกลม**
> - วงกลม คอร์ด และเส้นสัมผัส
> - ทฤษฎีบทเกี่ยวกับวงกลม

| # | Section | Must cover |
|---|---|---|
| 3 | Parts of a Circle | centre, radius, diameter, chord (คอร์ด), arc, tangent (เส้นสัมผัส), secant |
| 4 | Angle Theorems | central angle vs inscribed angle on the same arc; angle in a semicircle; inscribed angles on the same arc; cyclic quadrilaterals |
| 5 | Chord Theorems | perpendicular from the centre bisects a chord; equal chords |
| 6 | Tangent Theorems | tangent perpendicular to the radius; two tangents from an external point are equal |
| 7 | Common Problem Types | at least 3 `### Type N:` (find an angle; find a length; a short proof) |
| 8 | Real-World Examples, Cross-Links | link [[12_Analytic_Geometry]] (circles with equations, ม.4) |

- [ ] **chords (คอร์ด)**: at least 3 match(es) of `คอร์ด|chord`
- [ ] **tangents (เส้นสัมผัส)**: at least 3 match(es) of `เส้นสัมผัส|tangent`
- [ ] **inscribed angles (มุมในส่วนโค้งของวงกลม)**: at least 2 match(es) of `มุมในส่วนโค้ง|inscribed angle`
- [ ] **central angles (มุมที่จุดศูนย์กลาง)**: at least 2 match(es) of `มุมที่จุดศูนย์กลาง|central angle`
- [ ] **theorems stated**: at least 5 match(es) of `ทฤษฎีบท|theorem`
- [ ] **worked problem types**: at least 3 match(es) of `^###\s*Type\s+\d`

---

## 8 | Acceptance Criteria

- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP02` → PASS
- [ ] Global gates G1–G8 met; every theorem is stated correctly; every worked example recomputed
- [ ] Diagrams described in words or tables where mermaid cannot draw geometry; no ASCII art

## 9 | Hand-offs Expected (for MATH-WP08)

- `Mathematics - Overview`: ค2.2 ม.1–ม.3 rows → link the new notes; reverse index rows for 26–29
- `00_Fundamental Mathematics - Overview`: add notes 26–29

---

## 10 | Completion Report

_(Implementer fills this in. Format: [[01_Mathematics_Authoring_Spec]] §8.)_

## 11 | Audit Notes

_(Auditor only.)_
