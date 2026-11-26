---
type: knowledge-audit
vault: "F:/obsidian_note/general-knowledge"
baseline: "body-of-knowledge/Mathematics/Mathematics - Overview.md"
audited_on: 2026-11-26
auditor: "Edu (Educator)"
scope: "mathematics coverage audit against the official 2560 standards (ค1.1–ค3.2, 157 core indicators + 32 additional learning outcomes)"
---

# Knowledge Audit: Mathematics vs Official Standards (2026-11-26)

> **Baseline (authoritative scope):** [[Mathematics - Overview]], the standard × grade map built from the OBEC/IPST indicator book (revised B.E. 2560)
> **Audited content:** `Mathematics/Fundamental/` (20 notes) + `Mathematics/Advance/` (23 notes); `Mathematics/Cheat_Sheet/` (8 files) for formatting only
> **Method:** the full Thai text of all 157 indicators and 32 outcomes was extracted from the official PDF and checked against the notes with Thai and English keyword scans; grade rows in every Fundamental note and the year label of every Advance note were compared with the official grade; wikilink and formatting scans of `Mathematics/`. Marks are a first-pass scan, not a line-by-line review.
> **Responsibility split:** the baseline says *what the curriculum requires and where it lives*; this audit says *how well the vault covers it*; the plan [[00_Mathematics_Improvement_Plan]] says *what to build*.

---

## 0. Executive Summary

| Axis | Verdict | Confidence |
|---|---|---|
| **Core indicators (ป.1–ม.6)** | 🟡 **Strong at primary, weak at lower secondary**: 133 of 157 indicators (85%) are ✅; 20 are 🟨 and 4 are ❌, and 18 of those 24 sit at ม.1–ม.3 | Medium (keyword scan) |
| **Additional outcomes (ม.4–ม.6)** | 🟢 **Strong**: 31 of 32 outcomes present; only the law of sines and cosines is missing | Medium |
| **Grade placement** | 🔴 **Drift, as in science**: at least 10 of 20 Fundamental notes put a topic in a grade that contradicts the indicators (sets at ม.1, probability from ป.4, negative numbers at ป.5); 7 of 23 Advance notes carry the wrong year | High (checked against indicator text) |
| **Traceability** | 🟡 **No note cites a standard code** (0 of 43 notes have a `standards:` field) | High |
| **Formatting** | 🟢 Mostly clean: 0 unresolved wikilinks in notes, 0 double-backslash LaTeX, 25 mermaid blocks all on `flowchart`; 7 em-dashes in 2 notes and 76 in the two topic overviews; 17 broken `ควำ` in 6 cheat sheets | High |

**Bottom line:** primary mathematics (ป.1–ป.6) is covered except money and telling time. The real hole is **lower-secondary algebra and geometry (ม.1–ม.3)**: polynomials, factoring, quadratics, systems, transformations, similarity, trigonometric ratios and circle theorems either exist only in the ม.4 notes (written at ม.4 depth) or not at all. The second problem is **grade placement**: the vault teaches several topics years earlier than the official curriculum, which misleads a parent looking up "what my child learns this year".

---

## 1. Inventory

| Folder | Notes | Role |
|---|---:|---|
| `Mathematics/Fundamental/` | 20 | ป.1–ม.3 concept notes with grade-band tables |
| `Mathematics/Advance/` | 23 | ม.4–ม.6 science-math topics, year-labelled ค301–ค303 |
| `Mathematics/Cheat_Sheet/` | 8 | Formula summaries and a roadmap (not audited for coverage) |
| `body-of-knowledge/Mathematics/` | 13 | Topic overviews + the new standards map |

---

## 2. Coverage Matrix: Core Indicators

Cell = mark and number of indicators. ✅ every indicator in the cell is taught; 🟨 some are thin or only taught at ม.4+ depth; ❌ none is taught. `·` = no indicator.

| Standard | ป.1 | ป.2 | ป.3 | ป.4 | ป.5 | ป.6 | ม.1 | ม.2 | ม.3 | ม.4 | ม.5 | ม.6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ค1.1** | ✅ 5 | ✅ 8 | ✅ 11 | ✅ 16 | ✅ 9 | ✅ 12 | 🟨 3 | 🟨 2 | · | ✅ 1 | 🟨 1 | · |
| **ค1.2** | ✅ 1 | · | ✅ 1 | · | · | ✅ 1 | · | 🟨 2 | 🟨 2 | · | ✅ 2 | · |
| **ค1.3** | · | · | · | · | · | · | ✅ 3 | · | 🟨 3 | · | 🟨 1 | · |
| **ค2.1** | ✅ 2 | 🟨 6 | 🟨 13 | 🟨 3 | ✅ 4 | ✅ 3 | · | ✅ 2 | ✅ 2 | · | · | · |
| **ค2.2** | ✅ 1 | ✅ 1 | ✅ 1 | ✅ 2 | ✅ 4 | ✅ 4 | 🟨 2 | 🟨 5 | 🟨 3 | · | · | · |
| **ค3.1** | ✅ 1 | ✅ 1 | ✅ 2 | ✅ 1 | ✅ 2 | ✅ 1 | ✅ 1 | 🟨 1 | 🟨 1 | · | · | ✅ 1 |
| **ค3.2** | · | · | · | · | · | · | · | · | ✅ 1 | ✅ 2 | · | · |

### Weighted by indicator count

| Mark | Cells | Indicators | Share |
|---|---:|---:|---:|
| ✅ | 33 | 133 | 85% |
| 🟨 | 15 | 20 | 13% |
| ❌ | 0 | 4 | 3% |
| **Total** | 48 | **157** | 100% |

### Every indicator that is not ✅

| Code | Mark | Official indicator | Evidence |
|---|---|---|---|
| `ค1.1 ม.1/2` | 🟨 | เข้าใจและใช้สมบัติของเลขยกกำลังที่มีเลขชี้กำลังเป็นจำนวนเต็มบวกในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง | exponent laws only as 7 passing mentions in 02_Arithmetic_Operations; no lower-secondary treatment |
| `ค1.1 ม.2/1` | 🟨 | เข้าใจและใช้สมบัติของเลขยกกำลังที่มีเลขชี้กำลังเป็นจำนวนเต็มในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง | negative and zero exponents not taught below ม.4 |
| `ค1.1 ม.5/1` | 🟨 | เข้าใจความหมายและใช้สมบัติเกี่ยวกับการบวก การคูณ การเท่ากัน และการไม่เท่ากันของจำนวนจริงในรูปกรณฑ์และจำนวนจริงในรูปเลขยกกำลังที่มีเลขชี้กำลังเป็นจำนวนตรรกยะ | radicals and rational exponents: 0 hits for "กรณฑ์"/"rational exponent", 1 hit for a^(m/n) in 06 |
| `ค1.2 ม.2/1` | 🟨 | เข้าใจหลักการการดำเนินการของพหุนาม และใช้พหุนามในการแก้ปัญหาคณิตศาสตร์ | polynomials only in Advance 03 (labelled ม.4); 1 passing hit in Fundamental |
| `ค1.2 ม.2/2` | 🟨 | เข้าใจและใช้การแยกตัวประกอบของพหุนามดีกรีสองในการแก้ปัญหาคณิตศาสตร์ | factoring quadratics only in Advance 03 |
| `ค1.2 ม.3/1` | 🟨 | เข้าใจและใช้การแยกตัวประกอบของพหุนามที่มีดีกรีสูงกว่าสองในการแก้ปัญหาคณิตศาสตร์ | higher-degree factoring only in Advance 03 |
| `ค1.2 ม.3/2` | 🟨 | เข้าใจและใช้ความรู้เกี่ยวกับฟังก์ชัน กำลังสองในการแก้ปัญหาคณิตศาสตร์ | quadratic function/parabola: 2 hits in Fundamental 16; full treatment only in Advance 05/12 |
| `ค1.3 ม.3/1` | 🟨 | เข้าใจและใช้สมบัติของการไม่เท่ากันเพื่อวิเคราะห์และแก้ปัญหา โดยใช้ อสมการเชิงเส้นตัวแปรเดียว | linear inequalities: 6 hits in 11, placed at ม.2 |
| `ค1.3 ม.3/2` | 🟨 | ประยุกต์ใช้สมการกำลังสองตัวแปรเดียวในการแก้ปัญหาคณิตศาสตร์ | quadratic equations: 6 hits in 11, no dedicated section |
| `ค1.3 ม.3/3` | 🟨 | ประยุกต์ใช้ระบบสมการเชิงเส้นสองตัวแปรในการแก้ปัญหาคณิตศาสตร์ | systems: 3 hits in 11; full treatment only in Advance 04 (labelled ม.4) |
| `ค1.3 ม.5/1` | 🟨 | เข้าใจและใช้ความรู้เกี่ยวกับดอกเบี้ย และมูลค่าของเงินในการแก้ปัญหา | simple and compound interest in 08 and 06; 0 hits for present value, future value, annuity |
| `ค2.1 ป.2/1` | 🟨 | แสดงวิธีหาคำตอบของโจทย์ปัญหาเกี่ยวกับเวลาที่มีหน่วยเดี่ยวและเป็นหน่วยเดียวกัน | time: scattered mentions in 13, no telling-time or duration section |
| `ค2.1 ป.3/1` | ❌ | แสดงวิธีหาคำตอบของโจทย์ปัญหาเกี่ยวกับเงิน | money: 0 hits for บาท/สตางค์/coins outside 1 decimal example |
| `ค2.1 ป.3/2` | 🟨 | แสดงวิธีหาคำตอบของโจทย์ปัญหาเกี่ยวกับเวลา และระยะเวลา | time and duration problems thin |
| `ค2.1 ป.4/1` | 🟨 | แสดงวิธีหาคำตอบของโจทย์ปัญหาเกี่ยวกับเวลา | time problems thin |
| `ค2.2 ม.1/1` | 🟨 | ใช้ความรู้ทางเรขาคณิตและเครื่องมือ เช่น วงเวียนและสันตรง รวมทั้งโปรแกรม The Geometer’s Sketchpad หรือ โปรแกรมเรขาคณิตพลวัตอื่น ๆ เพื่อสร้าง รูปเรขาคณิต ตลอดจนนำความรู้เกี่ยวกับ การสร้างนี้ไปประยุกต์ใช้ในการแก้ปัญหา ในชีวิตจริง | constructions: 1 hit in 12; 0 hits for compass/straightedge/dynamic geometry |
| `ค2.2 ม.1/2` | ❌ | เข้าใจและใช้ความรู้ทางเรขาคณิตในการวิเคราะห์หาความสัมพันธ์ระหว่างรูปเรขาคณิตสองมิติและรูปเรขาคณิตสามมิติ | 2D-3D relationships (cross-sections, front/side/top views): 0 substantive hits |
| `ค2.2 ม.2/1` | 🟨 | ใช้ความรู้ทางเรขาคณิตและเครื่องมือ เช่น วงเวียนและสันตรง รวมทั้งโปรแกรม The Geometer’s Sketchpad หรือ โปรแกรมเรขาคณิตพลวัตอื่น ๆ เพื่อสร้าง รูปเรขาคณิต ตลอดจนนำความรู้เกี่ยวกับ การสร้างนี้ไปประยุกต์ใช้ในการแก้ปัญหา ในชีวิตจริง | constructions thin (see ม.1/1) |
| `ค2.2 ม.2/3` | ❌ | เข้าใจและใช้ความรู้เกี่ยวกับการแปลงทางเรขาคณิตในการแก้ปัญหาคณิตศาสตร์ และปัญหาในชีวิตจริง | transformations (translation, reflection, rotation): 1 passing hit |
| `ค2.2 ม.3/1` | 🟨 | เข้าใจและใช้สมบัติของรูปสามเหลี่ยมที่คล้ายกันในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง | similar triangles: 2 hits in 12 |
| `ค2.2 ม.3/2` | 🟨 | เข้าใจและใช้ความรู้เกี่ยวกับอัตราส่วน ตรีโกณมิติในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง | trigonometric ratios only in Advance 07 (labelled ม.4) |
| `ค2.2 ม.3/3` | ❌ | เข้าใจและใช้ทฤษฎีบทเกี่ยวกับวงกลมในการแก้ปัญหาคณิตศาสตร์ | circle theorems: 0 hits in the whole Mathematics folder |
| `ค3.1 ม.2/1` | 🟨 | เข้าใจและใช้ความรู้ทางสถิติในการนำเสนอข้อมูลและวิเคราะห์ข้อมูลจากแผนภาพจุด แผนภาพต้น - ใบ ฮิสโทแกรม และค่ากลางของข้อมูล และแปลความหมาย ผลลัพธ์ รวมทั้งนำสถิติไปใช้ในชีวิตจริงโดยใช้เทคโนโลยีที่เหมาะสม | dot plot 0 hits, stem-and-leaf 1, histogram 5 |
| `ค3.1 ม.3/1` | 🟨 | เข้าใจและใช้ความรู้ทางสถิติในการนำเสนอและวิเคราะห์ข้อมูลจากแผนภาพกล่อง และแปลความหมายผลลัพธ์รวมทั้งนำสถิติ ไปใช้ในชีวิตจริงโดยใช้เทคโนโลยีที่เหมาะสม | box plots only in Advance 19 |

---

## 3. Coverage Matrix: Additional Outcomes (ม.4–ม.6)

| Cell | Outcomes | Official topics | Vault notes | Mark | Gap |
|---|---:|---|---|---|---|
| `พีชคณิต ม.4 G1` | 3 | เซต; ตรรกศาสตร์; จำนวนจริงและพหุนาม | [[01_Sets_and_Logic]], [[02_Real_Numbers_and_Inequalities]] | ✅ | · |
| `พีชคณิต ม.5 G1` | 2 | จำนวนเชิงซ้อน | [[10_Complex_Numbers]] | ✅ | · |
| `พีชคณิต ม.4 G2` | 3 | ฟังก์ชัน; ฟังก์ชันเอกซ์โพเนนเชียลและ; ฟังก์ชันลอการิทึม | [[05_Functions]], [[06_Exponential_and_Logarithmic_Functions]] | ✅ | · |
| `พีชคณิต ม.5 G2` | 1 | ฟังก์ชันตรีโกณมิติ | [[07_Trigonometric_Functions]] | ✅ | · |
| `พีชคณิต ม.6 G2` | 4 | ลำดับและอนุกรม | [[08_Sequences_and_Series]] | ✅ | · |
| `พีชคณิต ม.4 G3` | 4 | จำนวนจริงและพหุนาม; ฟังก์ชันเอกซ์โพเนนเชียลและ; ฟังก์ชันลอการิทึม | [[03_Algebraic_Expressions]], [[02_Real_Numbers_and_Inequalities]], [[06_Exponential_and_Logarithmic_Functions]] | ✅ | · |
| `พีชคณิต ม.5 G3` | 6 | ฟังก์ชันตรีโกณมิติ; เมทริกซ์; จำนวนเชิงซ้อน | [[09_Trigonometric_Equations]], [[11_Matrices_and_Determinants]], [[10_Complex_Numbers]] | 🟨 | `พีชคณิต ม.5 G3/2`: law of sines / law of cosines: 0 hits |
| `เรขาคณิต ม.4 G1` | 1 | เรขาคณิตวิเคราะห์; เวกเตอร์ในสามมิติ | [[12_Analytic_Geometry]] | ✅ | · |
| `เรขาคณิต ม.5 G1` | 2 |  | [[13_Vectors]] | ✅ | · |
| `สถิติ ม.5 G1` | 2 | หลักการนับเบื้องต้น; ความน่าจะเป็น | [[17_Probability]] | ✅ | · |
| `สถิติ ม.6 G1` | 1 | การแจกแจงความน่าจะเป็นเบื้องต้น | [[18_Probability_Distributions]] | ✅ | · |
| `แคลคูลัส ม.6 G1` | 3 | แคลคูลัสเบื้องต้น | [[14_Limits_and_Continuity]], [[15_Differentiation]], [[16_Integration]] | ✅ | · |

11 of 12 cells ✅; 31 of 32 outcomes taught.

---

## 4. Findings Register (severity-ranked)

| ID | Severity | Finding | Evidence | Indicators affected |
|---|---|---|---|---:|
| **F1** | 🔴 | **Lower-secondary algebra has no Fundamental home.** Exponent laws (ม.1–ม.2), polynomials and factoring (ม.2–ม.3), quadratic equations and functions (ม.3), linear inequalities and systems (ม.3) are either absent from `Fundamental/` or reduced to a few lines in [[11_Basic_Algebra]]; full treatment exists only in Advance notes written for ม.4 | polynomial: 1 Fundamental hit vs 14 in [[03_Algebraic_Expressions]]; systems: full note only in [[04_Systems_of_Equations]] | 9 |
| **F2** | 🔴 | **Lower-secondary geometry is thin or missing.** Compass-and-straightedge construction, 2D–3D relationships (cross-sections, views), transformations, similar triangles, trigonometric ratios and circle theorems | transformations 1 hit; cross-sections 0; circle theorems 0 in the whole folder | 7 |
| **F3** | 🟡 | **Money and time are thin at primary.** No money note (บาท/สตางค์, change, money problems); telling time and duration are scattered | money: 1 decimal example; time: no dedicated section | 4 |
| **F4** | 🟡 | **Three ม.4–ม.6 topics missing.** Interest and the time value of money (present value, future value, annuity: core ค1.3 ม.5/1); radicals and rational exponents (core ค1.1 ม.5/1); the law of sines and cosines (`พีชคณิต ม.5 G3/2`) | PV/FV/annuity 0 hits; กรณฑ์ 0; law of sines/cosines 0 | 2 + 1 outcome |
| **F5** | 🟢 | **Data displays thin at ม.2–ม.3.** Dot plots, stem-and-leaf plots and box plots | dot plot 0, stem-and-leaf 1, box plot only in [[19_Statistics]] | 2 |
| **F6** | 🔴 | **Fundamental grade bands misplaced.** At least 10 of 20 notes have grade rows that contradict the official indicators (§8.1) | see §8.1 | n/a |
| **F7** | 🟡 | **Advance year labels misplaced.** 7 of 23 notes carry a year (ค301/ค302/ค303) different from the official outcome year (§8.2) | see §8.2 | n/a |
| **F8** | 🟡 | **No traceability.** 0 of 43 notes cite an indicator or outcome code; a report-card code cannot be looked up | `standards:` field in 0 files | all |
| **F9** | 🟡 | **Baseline overviews predate the standards map.** [[00_Fundamental Mathematics - Overview]] and [[01_Advance Mathematics (Sci-Math) - Overview]] list topics without codes, and will need the new notes; the two overviews carry 76 em-dashes; 17 broken `ควำ` (should be ความ) in 6 cheat sheets | em-dash scan; Thai QA scan | n/a |

---

## 5. Recommendations (priority order)

| # | Action | Closes | Size |
|---|---|---|---|
| 1 | Write four lower-secondary algebra notes: exponents, polynomials and factoring, quadratic equations and functions, systems of linear equations | F1 | 4 new notes |
| 2 | Write four lower-secondary geometry notes: constructions, transformations, similarity and trigonometric ratios, circle theorems | F2 | 4 new notes |
| 3 | Rebuild section 1 of all 20 Fundamental notes from the official indicators, with codes | F6, F8 | 20 section rewrites |
| 4 | Patch thin topics: cross-sections and views (12), linear inequalities (11), dot plots, stem-and-leaf and box plots (18) | F2, F5 | 3 patches |
| 5 | Write a time-and-money note (ป.2–ป.4) and an interest and time-value-of-money note (ม.5) | F3, F4 | 2 new notes |
| 6 | Re-label 7 Advance notes, add `standards`/`outcomes` to all 23, patch radicals (06) and the law of sines and cosines (09) | F4, F7, F8 | 23 metadata edits + 2 patches |
| 7 | Sync the baseline overviews, fix cheat-sheet Thai, update README counts | F9 | ~6 file edits |

Implementation is planned in [[00_Mathematics_Improvement_Plan]] (8 work packages, MATH-WP01 to MATH-WP08, with a checker tool for the re-audit).

---

## 6. Evidence Appendix

### 6.1 Keyword scan (hits per topic, `Mathematics/` excluding cheat sheets)

| Topic | Hits | Where |
|---|---:|---|
| polynomial / พหุนาม | 25 | Advance 03 (14), 05 (6); Fundamental 10 (1) |
| factoring polynomials | 10 | Advance 03 (8) |
| quadratic equation | 7 | Fundamental 11 (5) |
| quadratic function / parabola | 16 | Advance 12 (11), 05 (3); Fundamental 16 (2) |
| systems of equations | 8 | Advance 04 (8) |
| compass and straightedge / การสร้างทางเรขาคณิต | 2 | Fundamental 12 (2) |
| dynamic geometry (GSP, GeoGebra) | 0 | none |
| transformations (เลื่อนขนาน, สะท้อน, หมุน) | 3 | 1 each in Advance 07, 10, Fundamental 12 |
| similar triangles / คล้าย | 2 | Fundamental 12 |
| trigonometric ratios | 37 | Advance 07 (15), 09 (10); Fundamental 12 (1) |
| circle theorems | 1 | Advance 15 (unrelated) |
| cross-sections / views | 0 | none |
| dot plot / stem-and-leaf / box plot | 0 / 1 / 5 | Fundamental 18; Advance 19 |
| money (ธนบัตร, เหรียญ, การแลกเงิน) | 13 | Advance 22 (6), Fundamental 06 (3), 05 (2) |
| present value, future value, annuity | 0 | none |
| radicals / rational exponents | 0 | none |
| law of sines / cosines | 0 | none |

### 6.2 Formatting scan

| Check | Result |
|---|---|
| Unresolved wikilinks in `Mathematics/` | 0 |
| LaTeX commands written with a double backslash | 0 (all single, as required) |
| Mermaid blocks | 25, all `flowchart` |
| Em-dashes outside an H1 | 7 in 2 notes ([[02_Real_Numbers_and_Inequalities]]: 6, [[16_Coordinate_Plane]]: 1; their owners fix them under gate G5); 76 in [[00_Fundamental Mathematics - Overview]] (42) and [[01_Advance Mathematics (Sci-Math) - Overview]] (34) |
| Broken Thai `ควำ` | 17 in 6 cheat sheets (01: 1, 02: 1, 03: 2, 04: 8, 05: 4, 06: 1) |

---

## 7. Verdict

The mathematics collection is **close to curriculum-complete for ป.1–ป.6 (money and time aside) and for the ม.4–ม.6 science-math track**, and formatting is clean. Closing F1 and F2 (eight new lower-secondary notes) and F6 (grade realignment) would make it complete and trustworthy for every grade. Re-audit after the improvement plan lands; the plan's `standards:` and `outcomes:` fields make the next audit exact instead of keyword-based.

---

## 8. Grade-Placement Detail (F6, F7)

### 8.1 Fundamental grade-band tables (F6)

Each row is a topic that a note's "## 1 | Grade Band Breakdown" places at one grade while the official indicators place it at another.

| Note | Vault says | Official placement | Indicator |
|---|---|---|---|
| [[17_Sets]] | sets at ม.1–ม.3 | ม.4 (core) | `ค1.1 ม.4/1` |
| [[19_Probability]] | chance and experiments from ป.4; conditional probability at ม.3 | random experiments at ม.3; conditional probability is not in the core | `ค3.2 ม.3/1` |
| [[04_Integers]] | negative numbers introduced at ป.5–ป.6 | ม.1 | `ค1.1 ม.1/1` |
| [[09_Ratios_and_Proportions]] | ratios introduced at ป.5 | ratios at ป.6; the unitary method (บัญญัติไตรยางศ์) at ป.5 | `ค1.1 ป.6/2-3`, `ค1.1 ป.5/2` |
| [[03_Factors_Multiples_and_Number_Theory]] | factors and primes at ป.4, GCD/LCM at ป.6 | factors, primes, GCD and LCM together at ป.6 | `ค1.1 ป.6/4-6` |
| [[15_Volume_and_Surface_Area]] | prisms and cylinders at ม.1, pyramids and cones at ม.2 | prisms and cylinders at ม.2; pyramids, cones, spheres at ม.3 | `ค2.1 ม.2/1-2`, `ค2.1 ม.3/1-2` |
| [[18_Statistics_Data_Handling]] | bar graphs at ป.2, two-way tables at ป.3, line graphs at ป.4 | bar graphs and two-way tables at ป.4 (read) and ป.5 (draw); line graphs at ป.5 | `ค3.1 ป.4/1`, `ค3.1 ป.5/1-2` |
| [[11_Basic_Algebra]] | linear inequalities at ม.2 | ม.3 | `ค1.3 ม.3/1` |
| [[14_Area_and_Perimeter]] | area introduced at ป.3 | rectangle perimeter and area at ป.4 | `ค2.1 ป.4/3` |
| [[12_Geometry_Shapes]] | congruence at ป.6 | ม.2 | `ค2.2 ม.2/4` |

### 8.2 Advance year labels (F7)

| Note | Vault label | Official year | Basis |
|---|---|---|---|
| [[07_Trigonometric_Functions]] | ม.4 (ค301) | ม.5 | `พีชคณิต ม.5 G2/1` |
| [[08_Sequences_and_Series]] | ม.4 (ค301) | ม.6 | `พีชคณิต ม.6 G2/1-4` |
| [[09_Trigonometric_Equations]] | ม.4 (ค301) | ม.5 | `พีชคณิต ม.5 G3/1-2` |
| [[12_Analytic_Geometry]] | ม.5 (ค302) | ม.4 | `เรขาคณิต ม.4 G1/1` |
| [[14_Limits_and_Continuity]] | ม.5 (ค302) | ม.6 | `แคลคูลัส ม.6 G1/1` |
| [[15_Differentiation]] | ม.5 (ค302) | ม.6 | `แคลคูลัส ม.6 G1/2` |
| [[16_Integration]] | ม.5 (ค302) | ม.6 | `แคลคูลัส ม.6 G1/3` |

The other 16 Advance notes match the official year, or are enrichment notes with no official outcome: [[04_Systems_of_Equations]], [[20_Discrete_Mathematics]], [[21_Mathematical_Reasoning]], [[22_Linear_Programming]] (dropped from the 2560 curriculum), [[23_Differential_Equations]].
