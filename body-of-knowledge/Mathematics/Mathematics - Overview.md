---
tags: [overview, mathematics, thai-curriculum, standards, ipst, obec, primary, lower-secondary, upper-secondary]
created: 2026-11-26
source: "ตัวชี้วัดและสาระการเรียนรู้แกนกลาง กลุ่มสาระการเรียนรู้คณิตศาสตร์ (ฉบับปรับปรุง พ.ศ. 2560) ตามหลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พุทธศักราช 2551 (OBEC / IPST)"
---

# Mathematics: Strands and Standards Map (กลุ่มสาระการเรียนรู้คณิตศาสตร์)

> **Subject Area:** Mathematics for Basic Education (ป.1–ม.6)
> **Official structure:** 3 strands (สาระ), 7 standards (มาตรฐาน ค1.1–ค3.2), **157 core indicators (ตัวชี้วัด)**, plus **32 additional learning outcomes (ผลการเรียนรู้เพิ่มเติม)** for the ม.4–ม.6 science-math track, plus 5 mathematical skills and processes
> **Source:** OBEC/IPST indicator book, revised B.E. 2560 (2017), under the Basic Education Core Curriculum B.E. 2551
> **Coverage audit:** [[knowledge_audit_20261126_math-standards]] (how well the vault covers these standards: marks, gaps, findings)
> **Children of this map:** [[00_Fundamental Mathematics - Overview|Fundamental Mathematics]], [[01_Advance Mathematics (Sci-Math) - Overview|Mathematics (Sci-Math)]]

## What Is This?

The two overviews in this folder organize mathematics **by topic**, the way the vault is built. The Thai curriculum organizes it **by standard**: report cards, lesson plans and school documents say things like `ค 1.1 ป.4/7`. This note puts the two side by side.

- **Official lens:** 3 strands → 7 standards → indicators per grade
- **Vault lens:** `Mathematics/Fundamental` (20 notes, ป.1–ม.3) + `Mathematics/Advance` (23 notes, ม.4–ม.6)
- **This map:** one grid (standard × grade), with each cell linked to the notes that teach it today
- **Not in this map:** coverage judgments. Whether those notes are complete is audited separately in [[knowledge_audit_20261126_math-standards]]

### How to read an indicator code

Example: **`ค 1.1 ป.4/7`**

| Part | Value | Meaning |
|---|---|---|
| `ค` | ค | Learning area: คณิตศาสตร์ |
| `1` | 1 | Strand 1: จำนวนและพีชคณิต |
| `.1` | 1 | Standard 1 within that strand (numbers and operations) |
| `ป.4` | ป.4 | Grade: Prathom 4 |
| `/7` | 7 | Indicator number 7 at that grade |

**Parent use case:** a report card or homework sheet lists `ค 1.1 ป.4/7`. Go to row **ค1.1** of the grid, column **ป.4**, then to the strand table below for the linked note.

---

## The Structure

```mermaid
flowchart TD
    LA["กลุ่มสาระการเรียนรู้คณิตศาสตร์<br/>Mathematics"]
    LA --> CORE["Core: ตัวชี้วัด<br/>157 indicators, ป.1–ม.6<br/>every student"]
    LA --> ADD["Additional: ผลการเรียนรู้เพิ่มเติม<br/>32 outcomes, ม.4–ม.6<br/>science-math track"]
    LA --> SK["ทักษะและกระบวนการทางคณิตศาสตร์<br/>5 skills, every grade<br/>no separate indicators"]
    CORE --> S1["สาระที่ 1 จำนวนและพีชคณิต<br/>ค1.1 ค1.2 ค1.3<br/>84 indicators"]
    CORE --> S2["สาระที่ 2 การวัดและเรขาคณิต<br/>ค2.1 ค2.2<br/>58 indicators"]
    CORE --> S3["สาระที่ 3 สถิติและความน่าจะเป็น<br/>ค3.1 ค3.2<br/>15 indicators"]
    ADD --> AN["จำนวนและพีชคณิต<br/>23 outcomes"]
    ADD --> AM["การวัดและเรขาคณิต<br/>3 outcomes"]
    ADD --> AS["สถิติและความน่าจะเป็น<br/>3 outcomes"]
    ADD --> AC["แคลคูลัส<br/>3 outcomes"]
```

Two layers exist at ม.4–ม.6, and they are easy to confuse:

| Layer | Who takes it | Measured by | What it covers at ม.4–ม.6 |
|---|---|---|---|
| **Core (คณิตศาสตร์พื้นฐาน)** | Every student, every track | ตัวชี้วัด (indicators) | Only 8 indicators: sets and logic, counting and probability (ม.4); exponents and radicals, functions, sequences, interest and the value of money (ม.5); statistics (ม.6) |
| **Additional (คณิตศาสตร์เพิ่มเติม)** | Science-math (วิทย์-คณิต) students | ผลการเรียนรู้ (learning outcomes) | Sets and logic, real numbers, functions, exponential and logarithmic functions, trigonometry, complex numbers, matrices, analytic geometry, vectors, sequences, counting, probability distributions, calculus |

The vault's `Mathematics/Advance/` notes serve **both** layers: each one cites the core indicators and the additional outcomes it teaches. The additional layer has a strand of its own, **แคลคูลัส (calculus)**, that has no core counterpart.

---

## The 7 Standards

| Standard | Official focus (Thai) | English summary | Vault notes (main) |
|---|---|---|---|
| **ค1.1** | เข้าใจความหลากหลายของการแสดงจำนวน ระบบจำนวน การดำเนินการของจำนวน ผลที่เกิดขึ้นจากการดำเนินการ สมบัติของการดำเนินการ และนำไปใช้ | Number sense, number systems, the four operations and their properties, fractions, decimals, ratio, percent, exponents, real numbers | [[01_Numbers_and_Numeration]], [[02_Arithmetic_Operations]], [[05_Fractions]], [[06_Decimals]], [[09_Ratios_and_Proportions]], [[08_Percentages]], [[03_Factors_Multiples_and_Number_Theory]], [[07_Rational_Numbers]], [[01_Sets_and_Logic]], [[06_Exponential_and_Logarithmic_Functions]] |
| **ค1.2** | เข้าใจและวิเคราะห์แบบรูป ความสัมพันธ์ ฟังก์ชัน ลำดับและอนุกรม และนำไปใช้ | Patterns, polynomials and factoring, functions, sequences and series | [[10_Patterns_and_Algebraic_Thinking]], [[03_Algebraic_Expressions]], [[11_Basic_Algebra]], [[05_Functions]], [[08_Sequences_and_Series]] |
| **ค1.3** | ใช้นิพจน์ สมการ และอสมการ อธิบายความสัมพันธ์หรือช่วยแก้ปัญหาที่กำหนดให้ | Equations, inequalities, graphs of linear relationships, systems, interest and the value of money | [[11_Basic_Algebra]], [[16_Coordinate_Plane]], [[05_Functions]], [[04_Systems_of_Equations]], [[08_Percentages]], [[06_Exponential_and_Logarithmic_Functions]] |
| **ค2.1** | เข้าใจพื้นฐานเกี่ยวกับการวัด วัดและคาดคะเนขนาดของสิ่งที่ต้องการวัด และนำไปใช้ | Length, mass, capacity, time, money, angles, perimeter, area, surface area, volume | [[13_Measurement]], [[12_Geometry_Shapes]], [[14_Area_and_Perimeter]], [[15_Volume_and_Surface_Area]] |
| **ค2.2** | เข้าใจและวิเคราะห์รูปเรขาคณิต สมบัติของรูปเรขาคณิต ความสัมพันธ์ระหว่างรูปเรขาคณิต และทฤษฎีบททางเรขาคณิต และนำไปใช้ | 2D and 3D shapes, constructions, parallel lines, transformations, congruence, Pythagoras, similarity, trigonometric ratios, circle theorems | [[12_Geometry_Shapes]], [[07_Trigonometric_Functions]] |
| **ค3.1** | เข้าใจกระบวนการทางสถิติ และใช้ความรู้ทางสถิติในการแก้ปัญหา | Collecting, presenting and interpreting data: pictographs to box plots | [[18_Statistics_Data_Handling]], [[19_Statistics]] |
| **ค3.2** | เข้าใจหลักการนับเบื้องต้น ความน่าจะเป็น และนำไปใช้ | Counting principles and probability | [[19_Probability]], [[17_Probability]] |

---

## Mathematical Skills and Processes (ทักษะและกระบวนการทางคณิตศาสตร์)

The curriculum names five skills that run through every grade and every standard. They have no separate indicators; teachers assess them inside the content indicators. Vault home: [[20_Mathematical_Processes]].

| # | Skill (Thai) | English | What it means (official, abridged) |
|---|---|---|---|
| 1 | การแก้ปัญหา | Problem solving | Understand the problem, plan, choose a method, check that the answer is reasonable |
| 2 | การสื่อสารและการสื่อความหมายทางคณิตศาสตร์ | Mathematical communication | Use pictures, language and symbols to explain and present clearly |
| 3 | การเชื่อมโยง | Connections | Use mathematics across topics, other subjects and real life |
| 4 | การให้เหตุผล | Reasoning | Give, listen to and argue with reasons backed by mathematical facts |
| 5 | การคิดสร้างสรรค์ | Creative thinking | Extend existing ideas or create new ones |

---

## The Grid: Indicators per Standard × Grade

| Standard | ป.1 | ป.2 | ป.3 | ป.4 | ป.5 | ป.6 | ม.1 | ม.2 | ม.3 | ม.4 | ม.5 | ม.6 | **Total** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **ค1.1** | 5 | 8 | 11 | 16 | 9 | 12 | 3 | 2 | · | 1 | 1 | · | **68** |
| **ค1.2** | 1 | · | 1 | · | · | 1 | · | 2 | 2 | · | 2 | · | **9** |
| **ค1.3** | · | · | · | · | · | · | 3 | · | 3 | · | 1 | · | **7** |
| **ค2.1** | 2 | 6 | 13 | 3 | 4 | 3 | · | 2 | 2 | · | · | · | **35** |
| **ค2.2** | 1 | 1 | 1 | 2 | 4 | 4 | 2 | 5 | 3 | · | · | · | **23** |
| **ค3.1** | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | · | · | 1 | **12** |
| **ค3.2** | · | · | · | · | · | · | · | · | 1 | 2 | · | · | **3** |
| **All** | **10** | **16** | **28** | **22** | **19** | **21** | **9** | **12** | **12** | **3** | **4** | **1** | **157** |

`·` = the standard has no indicator at that grade (the topic may still appear as background content: for example ค1.2 at ป.2 and ป.4 is listed as "taught as a foundation but not assessed", มีการจัดการเรียนการสอนเพื่อเป็นพื้นฐาน แต่ไม่วัดผล).

### What the grid tells you

- **Primary is arithmetic-heavy:** ค1.1 alone holds 61 of the 116 ป.1–ป.6 indicators. Measurement (ค2.1) peaks at ป.3 with 13 indicators.
- **Lower secondary turns to algebra and geometry:** at ม.1–ม.3 the indicators spread across all seven standards; geometry (ค2.2) has its largest grade at ม.2 (5).
- **Probability starts late:** ค3.2 has no indicator before ม.3.
- **Core ม.4–ม.6 is thin by design:** 8 indicators in three years, because science-math students take the additional layer (32 outcomes) instead.

---

## Grade-Band View

| Band | Grades | Indicators | Vault folder |
|---|---|---:|---|
| Lower primary | ป.1–ป.3 | 54 | `Mathematics/Fundamental/` |
| Upper primary | ป.4–ป.6 | 62 | `Mathematics/Fundamental/` |
| Lower secondary | ม.1–ม.3 | 33 | `Mathematics/Fundamental/` |
| Upper secondary (core) | ม.4–ม.6 | 8 | `Mathematics/Advance/` |

---

## Strand-by-Strand Detail

Each row: the grade, the indicator range, the official core-content topics (สาระการเรียนรู้แกนกลาง headings), and the vault notes that teach that cell today. Full indicator text lives in the plan reference, `90_Mathematics_Official_Indicators_Reference`.

### สาระที่ 1 จำนวนและพีชคณิต (Number and Algebra)

#### ค1.1: Number sense, number systems, the four operations and their properties, fractions, decimals, ratio, percent, exponents, real numbers

| Grade | Indicators | Official topics | Vault notes |
|---|---|---|---|
| ป.1 | `ค1.1 ป.1/1-5` | จำนวนนับ ๑ ถึง ๑๐๐ และ ๐; การบวก การลบ จำนวนนับ ๑ ถึง ๑๐๐ และ ๐ | [[01_Numbers_and_Numeration]], [[02_Arithmetic_Operations]] |
| ป.2 | `ค1.1 ป.2/1-8` | จำนวนนับไม่เกิน ๑,๐๐๐ และ ๐; การบวก การลบ การคูณ การหาร | [[01_Numbers_and_Numeration]], [[02_Arithmetic_Operations]] |
| ป.3 | `ค1.1 ป.3/1-11` | จำนวนนับไม่เกิน ๑๐๐,๐๐๐ และ ๐; เศษส่วน; การบวก การลบ การคูณ การหารจำนวนนับ; ไม่เกิน ๑๐๐,๐๐๐ และ ๐; การบวก การลบเศษส่วน | [[01_Numbers_and_Numeration]], [[05_Fractions]], [[02_Arithmetic_Operations]] |
| ป.4 | `ค1.1 ป.4/1-16` | จำนวนนับที่มากกว่า ๑๐๐,๐๐๐ และ ๐; เศษส่วน; ทศนิยม; การบวก การลบ การคูณ การหารจำนวนนับ; ที่มากกว่า ๑๐๐,๐๐๐ และ ๐; การบวก การลบเศษส่วน; การบวก การลบทศนิยม | [[01_Numbers_and_Numeration]], [[05_Fractions]], [[06_Decimals]], [[02_Arithmetic_Operations]] |
| ป.5 | `ค1.1 ป.5/1-9` | จำนวนนับและ ๐ การบวก การลบ; การคูณ และการหาร; เศษส่วน และการบวก การลบ การคูณ; การหารเศษส่วน; การคูณ การหารทศนิยม; ร้อยละหรือเปอร์เซ็นต์ | [[06_Decimals]], [[09_Ratios_and_Proportions]], [[05_Fractions]], [[08_Percentages]] |
| ป.6 | `ค1.1 ป.6/1-12` | เศษส่วน; อัตราส่วน; จำนวนนับและ ๐; การบวก การลบ การคูณ การหารเศษส่วน; ทศนิยม และการบวก การลบ การคูณ การหาร; อัตราส่วนและร้อยละ | [[05_Fractions]], [[09_Ratios_and_Proportions]], [[03_Factors_Multiples_and_Number_Theory]], [[06_Decimals]], [[08_Percentages]] |
| ม.1 | `ค1.1 ม.1/1-3` | จำนวนตรรกยะ; อัตราส่วน | [[07_Rational_Numbers]], [[02_Arithmetic_Operations]], [[01_Numbers_and_Numeration]], [[09_Ratios_and_Proportions]] |
| ม.2 | `ค1.1 ม.2/1-2` | จำนวนตรรกยะ; จำนวนจริง | [[02_Arithmetic_Operations]], [[01_Numbers_and_Numeration]], [[07_Rational_Numbers]] |
| ม.4 | `ค1.1 ม.4/1` | เซต; ตรรกศาสตร์เบื้องต้น | [[01_Sets_and_Logic]] |
| ม.5 | `ค1.1 ม.5/1` | เลขยกกำลัง | [[06_Exponential_and_Logarithmic_Functions]] |

#### ค1.2: Patterns, polynomials and factoring, functions, sequences and series

| Grade | Indicators | Official topics | Vault notes |
|---|---|---|---|
| ป.1 | `ค1.2 ป.1/1` | แบบรูป | [[10_Patterns_and_Algebraic_Thinking]] |
| ป.3 | `ค1.2 ป.3/1` | แบบรูป | [[10_Patterns_and_Algebraic_Thinking]] |
| ป.6 | `ค1.2 ป.6/1` | แบบรูป | [[10_Patterns_and_Algebraic_Thinking]] |
| ม.2 | `ค1.2 ม.2/1-2` | พหุนาม; การแยกตัวประกอบของพหุนาม | [[03_Algebraic_Expressions]] |
| ม.3 | `ค1.2 ม.3/1-2` | การแยกตัวประกอบของพหุนาม; ฟังก์ชันกำลังสอง | [[03_Algebraic_Expressions]], [[11_Basic_Algebra]], [[05_Functions]] |
| ม.5 | `ค1.2 ม.5/1-2` | ลำดับและอนุกรม | [[05_Functions]], [[08_Sequences_and_Series]] |

#### ค1.3: Equations, inequalities, graphs of linear relationships, systems, interest and the value of money

| Grade | Indicators | Official topics | Vault notes |
|---|---|---|---|
| ม.1 | `ค1.3 ม.1/1-3` | สมการเชิงเส้นตัวแปรเดียว; สมการเชิงเส้นสองตัวแปร | [[11_Basic_Algebra]], [[16_Coordinate_Plane]] |
| ม.3 | `ค1.3 ม.3/1-3` | สมการกำลังสองตัวแปรเดียว; ระบบสมการ | [[11_Basic_Algebra]], [[05_Functions]], [[04_Systems_of_Equations]] |
| ม.5 | `ค1.3 ม.5/1` | _(content listed without a heading)_ | [[08_Percentages]], [[06_Exponential_and_Logarithmic_Functions]] |

### สาระที่ 2 การวัดและเรขาคณิต (Measurement and Geometry)

#### ค2.1: Length, mass, capacity, time, money, angles, perimeter, area, surface area, volume

| Grade | Indicators | Official topics | Vault notes |
|---|---|---|---|
| ป.1 | `ค2.1 ป.1/1-2` | ความยาว; น้ำหนัก; เวลา | [[13_Measurement]] |
| ป.2 | `ค2.1 ป.2/1-6` | ความยาว; น้ำหนัก; ปริมาตรและความจุ; เงิน | [[13_Measurement]] |
| ป.3 | `ค2.1 ป.3/1-13` | เวลา; ความยาว; น้ำหนัก; ปริมาตรและความจุ | [[13_Measurement]] |
| ป.4 | `ค2.1 ป.4/1-3` | การวัดและสร้างมุม; รูปสี่เหลี่ยมมุมฉาก | [[13_Measurement]], [[12_Geometry_Shapes]], [[14_Area_and_Perimeter]] |
| ป.5 | `ค2.1 ป.5/1-4` | ความยาว; น้ำหนัก; รูปเรขาคณิตสองมิติ | [[13_Measurement]], [[15_Volume_and_Surface_Area]], [[14_Area_and_Perimeter]] |
| ป.6 | `ค2.1 ป.6/1-3` | ปริมาตรและความจุ; รูปเรขาคณิตสองมิติ | [[15_Volume_and_Surface_Area]], [[14_Area_and_Perimeter]] |
| ม.2 | `ค2.1 ม.2/1-2` | ปริมาตร; พื้นที่ผิว | [[15_Volume_and_Surface_Area]] |
| ม.3 | `ค2.1 ม.3/1-2` | ปริมาตร | [[15_Volume_and_Surface_Area]] |

#### ค2.2: 2D and 3D shapes, constructions, parallel lines, transformations, congruence, Pythagoras, similarity, trigonometric ratios, circle theorems

| Grade | Indicators | Official topics | Vault notes |
|---|---|---|---|
| ป.1 | `ค2.2 ป.1/1` | รูปเรขาคณิตสองมิติและรูปเรขาคณิตสามมิติ; รูปเรขาคณิตสองมิติ | [[12_Geometry_Shapes]] |
| ป.2 | `ค2.2 ป.2/1` | รูปเรขาคณิตสองมิติ | [[12_Geometry_Shapes]] |
| ป.3 | `ค2.2 ป.3/1` | รูปเรขาคณิต | [[12_Geometry_Shapes]] |
| ป.4 | `ค2.2 ป.4/1-2` | รูปเรขาคณิต | [[12_Geometry_Shapes]] |
| ป.5 | `ค2.2 ป.5/1-4` | รูปเรขาคณิตสองมิติ; รูปเรขาคณิตสามมิติ | [[12_Geometry_Shapes]] |
| ป.6 | `ค2.2 ป.6/1-4` | รูปเรขาคณิตสามมิติ; การสร้างทางเรขาคณิต | [[12_Geometry_Shapes]] |
| ม.1 | `ค2.2 ม.1/1-2` | มิติสัมพันธ์ของรูปเรขาคณิต | [[12_Geometry_Shapes]] |
| ม.2 | `ค2.2 ม.2/1-5` | การสร้างทางเรขาคณิต; เส้นขนาน; การแปลงทางเรขาคณิต; ความเท่ากันทุกประการ; ทฤษฎีบทพีทาโกรัส | [[12_Geometry_Shapes]] |
| ม.3 | `ค2.2 ม.3/1-3` | ความคล้าย; อัตราส่วนตรีโกณมิติ; วงกลม | [[12_Geometry_Shapes]], [[07_Trigonometric_Functions]] |

### สาระที่ 3 สถิติและความน่าจะเป็น (Statistics and Probability)

#### ค3.1: Collecting, presenting and interpreting data: pictographs to box plots

| Grade | Indicators | Official topics | Vault notes |
|---|---|---|---|
| ป.1 | `ค3.1 ป.1/1` | การนำเสนอข้อมูล | [[18_Statistics_Data_Handling]] |
| ป.2 | `ค3.1 ป.2/1` | การนำเสนอข้อมูล | [[18_Statistics_Data_Handling]] |
| ป.3 | `ค3.1 ป.3/1-2` | การเก็บรวบรวมข้อมูลและการนำเสนอข้อมูล | [[18_Statistics_Data_Handling]] |
| ป.4 | `ค3.1 ป.4/1` | การนำเสนอข้อมูล | [[18_Statistics_Data_Handling]] |
| ป.5 | `ค3.1 ป.5/1-2` | การนำเสนอข้อมูล | [[18_Statistics_Data_Handling]] |
| ป.6 | `ค3.1 ป.6/1` | การนำเสนอข้อมูล | [[18_Statistics_Data_Handling]] |
| ม.1 | `ค3.1 ม.1/1` | สถิติ | [[18_Statistics_Data_Handling]] |
| ม.2 | `ค3.1 ม.2/1` | สถิติ | [[18_Statistics_Data_Handling]] |
| ม.3 | `ค3.1 ม.3/1` | _(content listed without a heading)_ | [[18_Statistics_Data_Handling]] |
| ม.6 | `ค3.1 ม.6/1` | _(content listed without a heading)_ | [[19_Statistics]] |

#### ค3.2: Counting principles and probability

| Grade | Indicators | Official topics | Vault notes |
|---|---|---|---|
| ม.3 | `ค3.2 ม.3/1` | ความน่าจะเป็น | [[19_Probability]] |
| ม.4 | `ค3.2 ม.4/1-2` | หลักการนับเบื้องต้น; ความน่าจะเป็น | [[17_Probability]] |

---

## Additional layer: ม.4–ม.6 science-math track

The additional outcomes are printed in six tables. Numbering restarts in each table and grade, so the vault uses **table numbers** in its codes:

| Code part | Official strand | Tables |
|---|---|---|
| `พีชคณิต` | สาระจำนวนและพีชคณิต | G1 sets, logic, real numbers, complex numbers · G2 functions, sequences and series · G3 equations, trigonometric equations, matrices |
| `เรขาคณิต` | สาระการวัดและเรขาคณิต | G1 analytic geometry, vectors |
| `สถิติ` | สาระสถิติและความน่าจะเป็น | G1 counting, probability, distributions |
| `แคลคูลัส` | สาระแคลคูลัส | G1 limits, derivatives, integrals |

Example: `พีชคณิต ม.5 G3/2` = algebra strand, ม.5, table 3, outcome 2 (law of cosines and law of sines). These codes are a vault convention; the book prints only the grade and the number.

### จำนวนและพีชคณิต (Number and Algebra): 23 outcomes

| Code range | Outcomes | Official topics | Vault notes |
|---|---:|---|---|
| `พีชคณิต ม.4 G1/1-3` | 3 | เซต; ตรรกศาสตร์; จำนวนจริงและพหุนาม | [[01_Sets_and_Logic]], [[02_Real_Numbers_and_Inequalities]] |
| `พีชคณิต ม.5 G1/1-2` | 2 | จำนวนเชิงซ้อน | [[10_Complex_Numbers]] |
| `พีชคณิต ม.4 G2/1-3` | 3 | ฟังก์ชัน; ฟังก์ชันเอกซ์โพเนนเชียลและ; ฟังก์ชันลอการิทึม | [[05_Functions]], [[06_Exponential_and_Logarithmic_Functions]] |
| `พีชคณิต ม.5 G2/1` | 1 | ฟังก์ชันตรีโกณมิติ | [[07_Trigonometric_Functions]] |
| `พีชคณิต ม.6 G2/1-4` | 4 | ลำดับและอนุกรม | [[08_Sequences_and_Series]] |
| `พีชคณิต ม.4 G3/1-4` | 4 | จำนวนจริงและพหุนาม; ฟังก์ชันเอกซ์โพเนนเชียลและ; ฟังก์ชันลอการิทึม | [[03_Algebraic_Expressions]], [[02_Real_Numbers_and_Inequalities]], [[06_Exponential_and_Logarithmic_Functions]] |
| `พีชคณิต ม.5 G3/1-6` | 6 | ฟังก์ชันตรีโกณมิติ; เมทริกซ์; จำนวนเชิงซ้อน | [[09_Trigonometric_Equations]], [[11_Matrices_and_Determinants]], [[10_Complex_Numbers]] |

### การวัดและเรขาคณิต (Measurement and Geometry): 3 outcomes

| Code range | Outcomes | Official topics | Vault notes |
|---|---:|---|---|
| `เรขาคณิต ม.4 G1/1` | 1 | เรขาคณิตวิเคราะห์; เวกเตอร์ในสามมิติ | [[12_Analytic_Geometry]] |
| `เรขาคณิต ม.5 G1/1-2` | 2 | _(content listed without a heading)_ | [[13_Vectors]] |

### สถิติและความน่าจะเป็น (Statistics and Probability): 3 outcomes

| Code range | Outcomes | Official topics | Vault notes |
|---|---:|---|---|
| `สถิติ ม.5 G1/1-2` | 2 | หลักการนับเบื้องต้น; ความน่าจะเป็น | [[17_Probability]] |
| `สถิติ ม.6 G1/1` | 1 | การแจกแจงความน่าจะเป็นเบื้องต้น | [[18_Probability_Distributions]] |

### แคลคูลัส (Calculus): 3 outcomes

| Code range | Outcomes | Official topics | Vault notes |
|---|---:|---|---|
| `แคลคูลัส ม.6 G1/1-3` | 3 | แคลคูลัสเบื้องต้น | [[14_Limits_and_Continuity]], [[15_Differentiation]], [[16_Integration]] |

---

## Vault → Standard Reverse Index

Which official codes each existing note teaches today. Notes not listed under a code are support or enrichment notes (reason given).

| Note | Core indicators | Additional outcomes | Remark |
|---|---|---|---|
| [[01_Numbers_and_Numeration]] | `ค1.1 ป.1/1-3`, `ค1.1 ป.2/1-3`, `ค1.1 ป.3/1-2`, `ค1.1 ป.4/1-2`, `ค1.1 ม.1/2`, `ค1.1 ม.2/1` | · |  |
| [[02_Arithmetic_Operations]] | `ค1.1 ป.1/4-5`, `ค1.1 ป.2/4-8`, `ค1.1 ป.3/5-9`, `ค1.1 ป.4/7-12`, `ค1.1 ม.1/2`, `ค1.1 ม.2/1` | · |  |
| [[03_Factors_Multiples_and_Number_Theory]] | `ค1.1 ป.6/4-6` | · |  |
| [[04_Integers]] | · | · | Integers are part of ค1.1 ม.1/1 (homed in `07_Rational_Numbers`): this note teaches the integer half of that indicator. |
| [[05_Fractions]] | `ค1.1 ป.3/3-4`, `ค1.1 ป.3/10-11`, `ค1.1 ป.4/3-4`, `ค1.1 ป.4/13-14`, `ค1.1 ป.5/3-5`, `ค1.1 ป.6/1`, `ค1.1 ป.6/7-8` | · |  |
| [[06_Decimals]] | `ค1.1 ป.4/5-6`, `ค1.1 ป.4/15-16`, `ค1.1 ป.5/1`, `ค1.1 ป.5/6-8`, `ค1.1 ป.6/9-10` | · |  |
| [[07_Rational_Numbers]] | `ค1.1 ม.1/1`, `ค1.1 ม.2/2` | · |  |
| [[08_Percentages]] | `ค1.1 ป.5/9`, `ค1.1 ป.6/12`, `ค1.3 ม.5/1` | · |  |
| [[09_Ratios_and_Proportions]] | `ค1.1 ป.5/2`, `ค1.1 ป.6/2-3`, `ค1.1 ป.6/11`, `ค1.1 ม.1/3` | · |  |
| [[10_Patterns_and_Algebraic_Thinking]] | `ค1.2 ป.1/1`, `ค1.2 ป.3/1`, `ค1.2 ป.6/1` | · |  |
| [[11_Basic_Algebra]] | `ค1.2 ม.3/2`, `ค1.3 ม.1/1`, `ค1.3 ม.3/1`, `ค1.3 ม.3/2`, `ค1.3 ม.3/3` | · |  |
| [[12_Geometry_Shapes]] | `ค2.1 ป.4/2`, `ค2.2 ป.1/1`, `ค2.2 ป.2/1`, `ค2.2 ป.3/1`, `ค2.2 ป.4/1-2`, `ค2.2 ป.5/1-4`, `ค2.2 ป.6/1-4`, `ค2.2 ม.1/1`, `ค2.2 ม.1/2`, `ค2.2 ม.2/1`, `ค2.2 ม.2/2`, `ค2.2 ม.2/4-5`, `ค2.2 ม.3/1-2` | · |  |
| [[13_Measurement]] | `ค2.1 ป.1/1-2`, `ค2.1 ป.2/1`, `ค2.1 ป.2/2-6`, `ค2.1 ป.3/1-2`, `ค2.1 ป.3/3-13`, `ค2.1 ป.4/1`, `ค2.1 ป.5/1-2` | · |  |
| [[14_Area_and_Perimeter]] | `ค2.1 ป.4/3`, `ค2.1 ป.5/4`, `ค2.1 ป.6/2-3` | · |  |
| [[15_Volume_and_Surface_Area]] | `ค2.1 ป.5/3`, `ค2.1 ป.6/1`, `ค2.1 ม.2/1-2`, `ค2.1 ม.3/1-2` | · |  |
| [[16_Coordinate_Plane]] | `ค1.3 ม.1/2-3` | · |  |
| [[17_Sets]] | · | · | Sets are officially introduced at ม.4 (ค1.1 ม.4/1, home: `01_Sets_and_Logic`): this note is an early-start enrichment note. |
| [[18_Statistics_Data_Handling]] | `ค3.1 ป.1/1`, `ค3.1 ป.2/1`, `ค3.1 ป.3/1-2`, `ค3.1 ป.4/1`, `ค3.1 ป.5/1-2`, `ค3.1 ป.6/1`, `ค3.1 ม.1/1`, `ค3.1 ม.2/1`, `ค3.1 ม.3/1` | · |  |
| [[19_Probability]] | `ค3.2 ม.3/1` | · |  |
| [[20_Mathematical_Processes]] | · | · | Mathematical skills and processes (ทักษะและกระบวนการทางคณิตศาสตร์) run through every standard; no indicator is homed here. |
| [[01_Sets_and_Logic]] | `ค1.1 ม.4/1` | `พีชคณิต ม.4 G1/1-2` |  |
| [[02_Real_Numbers_and_Inequalities]] | · | `พีชคณิต ม.4 G1/3`, `พีชคณิต ม.4 G3/2-3` |  |
| [[03_Algebraic_Expressions]] | `ค1.2 ม.2/1-2`, `ค1.2 ม.3/1` | `พีชคณิต ม.4 G3/1` |  |
| [[04_Systems_of_Equations]] | `ค1.3 ม.3/3` | · | teaches the topic today; no official outcome of its own (bridge or enrichment note) |
| [[05_Functions]] | `ค1.2 ม.3/2`, `ค1.2 ม.5/1`, `ค1.3 ม.3/2` | `พีชคณิต ม.4 G2/1-2` |  |
| [[06_Exponential_and_Logarithmic_Functions]] | `ค1.1 ม.5/1`, `ค1.3 ม.5/1` | `พีชคณิต ม.4 G2/3`, `พีชคณิต ม.4 G3/4` |  |
| [[07_Trigonometric_Functions]] | `ค2.2 ม.3/1-2` | `พีชคณิต ม.5 G2/1` |  |
| [[08_Sequences_and_Series]] | `ค1.2 ม.5/2` | `พีชคณิต ม.6 G2/1-4` |  |
| [[09_Trigonometric_Equations]] | · | `พีชคณิต ม.5 G3/1-2` |  |
| [[10_Complex_Numbers]] | · | `พีชคณิต ม.5 G1/1-2`, `พีชคณิต ม.5 G3/6` |  |
| [[11_Matrices_and_Determinants]] | · | `พีชคณิต ม.5 G3/3-5` |  |
| [[12_Analytic_Geometry]] | · | `เรขาคณิต ม.4 G1/1` |  |
| [[13_Vectors]] | · | `เรขาคณิต ม.5 G1/1-2` |  |
| [[14_Limits_and_Continuity]] | · | `แคลคูลัส ม.6 G1/1` |  |
| [[15_Differentiation]] | · | `แคลคูลัส ม.6 G1/2` |  |
| [[16_Integration]] | · | `แคลคูลัส ม.6 G1/3` |  |
| [[17_Probability]] | `ค3.2 ม.4/1-2` | `สถิติ ม.5 G1/1-2` |  |
| [[18_Probability_Distributions]] | · | `สถิติ ม.6 G1/1` |  |
| [[19_Statistics]] | `ค3.1 ม.6/1` | · |  |
| [[20_Discrete_Mathematics]] | · | · | Not in the 2560 additional outcomes; counting principles live in `17_Probability`. |
| [[21_Mathematical_Reasoning]] | · | · | Proof and reasoning extend the logic outcome homed in `01_Sets_and_Logic`. |
| [[22_Linear_Programming]] | · | · | Linear programming was dropped from the 2560 curriculum. |
| [[23_Differential_Equations]] | · | · | University-level extension of 15 and 16. |

---

## Knowledge Connections

- [[00_Fundamental Mathematics - Overview]]: the topic view of ป.1–ม.3
- [[01_Advance Mathematics (Sci-Math) - Overview]]: the topic view of ม.4–ม.6
- [[05 Mathematical Processes - Overview]]: the five skills in more depth
- [[Science - Overview]]: the matching standards map for science, built the same way
- [[Body of Knowledge - Overview]]: all learning areas

## References

- สำนักงานคณะกรรมการการศึกษาขั้นพื้นฐาน, สถาบันส่งเสริมการสอนวิทยาศาสตร์และเทคโนโลยี. (2560). *ตัวชี้วัดและสาระการเรียนรู้แกนกลาง กลุ่มสาระการเรียนรู้คณิตศาสตร์ (ฉบับปรับปรุง พ.ศ. 2560) ตามหลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พุทธศักราช 2551*. กระทรวงศึกษาธิการ. https://academic.obec.go.th/web/images/document/1580786328_d_1.pdf
- IPST mathematics textbooks and curriculum page: https://www.ipst.ac.th/curriculum
