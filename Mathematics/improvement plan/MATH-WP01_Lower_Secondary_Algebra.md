---
type: work-package
id: MATH-WP01
title: "Lower-secondary algebra: four new notes"
status: ready
priority: P1
closes: [F1, F8]
depends: none
owner: ""
created: 2026-11-26
tags: [improvement-plan, mathematics, work-package]
---

# MATH-WP01: Lower-Secondary Algebra (พีชคณิต ม.1–ม.3)

> **Goal:** give the ม.1–ม.3 algebra indicators a home at the right depth: exponents, polynomials and factoring, quadratic equations and functions, and systems of linear equations. Four new notes, 9 indicators.
> **Closes:** F1 🔴 (lower-secondary algebra lives only in ม.4 notes), F8 for these notes · **Priority:** P1 · **Depends on:** none · **Size:** 4 new notes (7–14 KB each)
> **Read first:** [[01_Mathematics_Authoring_Spec]] (Fundamental template) · [[00_Mathematics_Improvement_Plan]]

---

## 1 | Why

The audit found 1 Fundamental hit for "polynomial" against 14 in [[03_Algebraic_Expressions]], and full treatment of systems only in [[04_Systems_of_Equations]], both labelled ม.4 and written at ม.4 depth (audit F1). A parent of a ม.2 child has no note for what the child studies this year.

## 2 | Scope (files you own)

| File | Action | Indicators |
|---|---|---|
| `Mathematics/Fundamental/21_Exponents_and_Scientific_Notation.md` | **Create** | `ค1.1 ม.1/2`, `ค1.1 ม.2/1` |
| `Mathematics/Fundamental/22_Polynomials_and_Factoring.md` | **Create** | `ค1.2 ม.2/1-2`, `ค1.2 ม.3/1` |
| `Mathematics/Fundamental/23_Quadratic_Equations_and_Functions.md` | **Create** | `ค1.2 ม.3/2`, `ค1.3 ม.3/2` |
| `Mathematics/Fundamental/24_Systems_of_Linear_Equations.md` | **Create** | `ค1.3 ม.3/3` |

Out of scope: [[11_Basic_Algebra]] (MATH-WP05 adds linear inequalities there), the Advance notes (MATH-WP07), any baseline file (MATH-WP08). Link the other three new notes in backticks until they exist.

## 3 | Read First (existing notes to link and stay consistent with)

[[02_Arithmetic_Operations]] · [[07_Rational_Numbers]] · [[10_Patterns_and_Algebraic_Thinking]] · [[11_Basic_Algebra]] · [[16_Coordinate_Plane]] · [[03_Algebraic_Expressions]] · [[04_Systems_of_Equations]] · [[05_Functions]] · [[06_Exponential_and_Logarithmic_Functions]]

---

## 4 | Deliverable A: `21_Exponents_and_Scientific_Notation`

**Title:** `# Exponents and Scientific Notation: เลขยกกำลังและสัญกรณ์วิทยาศาสตร์`

**Frontmatter (copy exactly):**

```yaml
standards: ["ค1.1 ม.1/2", "ค1.1 ม.2/1"]
```

**Indicators homed here:**

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค1.1 ม.1/2` | เข้าใจและใช้สมบัติของเลขยกกำลังที่มีเลขชี้กำลังเป็นจำนวนเต็มบวกในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง |
| `ค1.1 ม.2/1` | เข้าใจและใช้สมบัติของเลขยกกำลังที่มีเลขชี้กำลังเป็นจำนวนเต็มในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง |

> [!note]- Core content for ค1.1 ม.1 (สาระการเรียนรู้แกนกลาง)
> **จำนวนตรรกยะ**
> - จำนวนเต็ม
> - สมบัติของจำนวนเต็ม
> - ทศนิยมและเศษส่วน
> - จำนวนตรรกยะและสมบัติของ จำนวนตรรกยะ
> - เลขยกกำลังที่มีเลขชี้กำลังเป็น จำนวนเต็มบวก
> - การนำความรู้เกี่ยวกับจำนวนเต็ม จำนวนตรรกยะ และเลขยกกำลังไปใช้ ในการแก้ปัญหา
> **อัตราส่วน**
> - อัตราส่วนของจำนวนหลาย ๆ จำนวน
> - สัดส่วน
> - การนำความรู้เกี่ยวกับอัตราส่วน สัดส่วน และร้อยละไปใช้ในการแก้ปัญหา

> [!note]- Core content for ค1.1 ม.2 (สาระการเรียนรู้แกนกลาง)
> **จำนวนตรรกยะ**
> - เลขยกกำลังที่มีเลขชี้กำลังเป็นจำนวนเต็ม
> - การนำความรู้เกี่ยวกับเลขยกกำลัง ไปใช้ในการแก้ปัญหา
> **จำนวนจริง**
> - จำนวนอตรรกยะ
> - จำนวนจริง
> - รากที่สองและรากที่สามของจำนวนตรรกยะ
> - การนำความรู้เกี่ยวกับจำนวนจริงไปใช้

| # | Section | Must cover |
|---|---|---|
| 3 | Meaning of $a^n$ | base and exponent (ฐาน, เลขชี้กำลัง), repeated multiplication, reading aloud in Thai |
| 4 | Laws of Exponents (ม.1) | product, quotient, power of a power, power of a product and quotient, positive integer exponents |
| 5 | Zero and Negative Exponents (ม.2) | why $a^0 = 1$ and $a^{-n} = \frac{1}{a^n}$ follow from the quotient law; integer exponents |
| 6 | Scientific Notation | $A \times 10^n$ with $1 \le A < 10$; very large and very small numbers (distance to the Sun, size of a bacterium); calculating in scientific notation |
| 7 | Common Problem Types | at least 3 `### Type N:` (simplify with laws; negative exponents; scientific-notation word problem) |
| 8 | Real-World Examples, Cross-Links | |

- [ ] **exponent laws (เลขยกกำลัง)**: at least 6 match(es) of `เลขยกกำลัง|exponent`
- [ ] **zero and negative exponents**: at least 3 match(es) of `a\^\{?0\}?|a\^\{-|\^\{-\s*n\}|เลขชี้กำลังเป็นศูนย์|เลขชี้กำลังเป็นจำนวนเต็มลบ|negative exponent|zero exponent`
- [ ] **scientific notation (สัญกรณ์วิทยาศาสตร์)**: at least 3 match(es) of `สัญกรณ์วิทยาศาสตร์|scientific notation`
- [ ] **worked problem types**: at least 3 match(es) of `^###\s*Type\s+\d`

---

## 5 | Deliverable B: `22_Polynomials_and_Factoring`

**Title:** `# Polynomials and Factoring: พหุนามและการแยกตัวประกอบ`

```yaml
standards: ["ค1.2 ม.2/1-2", "ค1.2 ม.3/1"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค1.2 ม.2/1` | เข้าใจหลักการการดำเนินการของพหุนาม และใช้พหุนามในการแก้ปัญหาคณิตศาสตร์ |
| `ค1.2 ม.2/2` | เข้าใจและใช้การแยกตัวประกอบของพหุนามดีกรีสองในการแก้ปัญหาคณิตศาสตร์ |
| `ค1.2 ม.3/1` | เข้าใจและใช้การแยกตัวประกอบของพหุนามที่มีดีกรีสูงกว่าสองในการแก้ปัญหาคณิตศาสตร์ |

> [!note]- Core content for ค1.2 ม.2 (สาระการเรียนรู้แกนกลาง)
> **พหุนาม**
> - พหุนาม
> - การบวก การลบ และการคูณของพหุนาม
> - การหารพหุนามด้วยเอกนามที่มีผลหาร เป็นพหุนาม
> **การแยกตัวประกอบของพหุนาม**
> - การแยกตัวประกอบของพหุนามดีกรีสอง โดยใช้ o สมบัติการแจกแจง o กำลังสองสมบูรณ์ o ผลต่างของกำลังสอง

> [!note]- Core content for ค1.2 ม.3 (สาระการเรียนรู้แกนกลาง)
> **การแยกตัวประกอบของพหุนาม**
> - การแยกตัวประกอบของพหุนามดีกรี สูงกว่าสอง
> **ฟังก์ชันกำลังสอง**
> - กราฟของฟังก์ชันกำลังสอง
> - การนำความรู้เกี่ยวกับฟังก์ชันกำลังสอง ไปใช้ในการแก้ปัญหา

| # | Section | Must cover |
|---|---|---|
| 3 | Monomials and Polynomials (ม.2) | terms, coefficients, degree (ดีกรี), like terms (พจน์ที่คล้ายกัน); adding, subtracting, multiplying; dividing a polynomial by a monomial |
| 4 | Factoring Degree-Two Polynomials (ม.2) | common factor; $ax^2 + bx + c$; perfect squares; difference of two squares; an area-model or algebra-tile picture as a mermaid diagram or table |
| 5 | Factoring Above Degree Two (ม.3) | grouping; sum and difference of cubes; factoring that reduces to degree two |
| 6 | Common Problem Types | at least 3 `### Type N:` |
| 7 | Real-World Examples, Cross-Links | link [[03_Algebraic_Expressions]] as the ม.4 continuation (factor and remainder theorems) |

- [ ] **monomials (เอกนาม)**: at least 3 match(es) of `เอกนาม|monomial`
- [ ] **polynomials (พหุนาม)**: at least 6 match(es) of `พหุนาม|polynomial`
- [ ] **factoring (การแยกตัวประกอบ)**: at least 6 match(es) of `แยกตัวประกอบ|factori[sz]`
- [ ] **perfect squares and difference of squares**: at least 3 match(es) of `กำลังสองสมบูรณ์|perfect square|ผลต่างของกำลังสอง|difference of (two )?squares`
- [ ] **degree above two (sum/difference of cubes)**: at least 2 match(es) of `ผลบวกของกำลังสาม|ผลต่างของกำลังสาม|sum of (two )?cubes|difference of (two )?cubes`
- [ ] **worked problem types**: at least 3 match(es) of `^###\s*Type\s+\d`

---

## 6 | Deliverable C: `23_Quadratic_Equations_and_Functions`

**Title:** `# Quadratic Equations and Functions: สมการกำลังสองตัวแปรเดียวและฟังก์ชันกำลังสอง`

```yaml
standards: ["ค1.2 ม.3/2", "ค1.3 ม.3/2"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค1.2 ม.3/2` | เข้าใจและใช้ความรู้เกี่ยวกับฟังก์ชัน กำลังสองในการแก้ปัญหาคณิตศาสตร์ |
| `ค1.3 ม.3/2` | ประยุกต์ใช้สมการกำลังสองตัวแปรเดียวในการแก้ปัญหาคณิตศาสตร์ |

> [!note]- Core content for ค1.2 ม.3 (สาระการเรียนรู้แกนกลาง)
> **การแยกตัวประกอบของพหุนาม**
> - การแยกตัวประกอบของพหุนามดีกรี สูงกว่าสอง
> **ฟังก์ชันกำลังสอง**
> - กราฟของฟังก์ชันกำลังสอง
> - การนำความรู้เกี่ยวกับฟังก์ชันกำลังสอง ไปใช้ในการแก้ปัญหา

> [!note]- Core content for ค1.3 ม.3 (สาระการเรียนรู้แกนกลาง)
> - อสมการเชิงเส้นตัวแปรเดียว
> - การแก้อสมการเชิงเส้นตัวแปรเดียว
> - การนำความรู้เกี่ยวกับการแก้อสมการ เชิงเส้นตัวแปรเดียวไปใช้ในการแก้ปัญหา
> **สมการกำลังสองตัวแปรเดียว**
> - สมการกำลังสองตัวแปรเดียว
> - การแก้สมการกำลังสองตัวแปรเดียว
> - การนำความรู้เกี่ยวกับการแก้สมการ กำลังสองตัวแปรเดียวไปใช้ในการแก้ปัญหา
> **ระบบสมการ**
> - ระบบสมการเชิงเส้นสองตัวแปร
> - การแก้ระบบสมการเชิงเส้นสองตัวแปร
> - การนำความรู้เกี่ยวกับการแก้ระบบ สมการเชิงเส้นสองตัวแปรไปใช้ ในการแก้ปัญหา

| # | Section | Must cover |
|---|---|---|
| 3 | Solving $ax^2 + bx + c = 0$ | by factoring, completing the square, and the quadratic formula; the discriminant and number of real roots |
| 4 | Applying Quadratic Equations | area, number and motion word problems; checking answers that do not fit the context |
| 5 | Quadratic Functions $y = ax^2 + bx + c$ | the parabola (พาราโบลา), vertex (จุดยอด), axis of symmetry, opening up or down, maximum and minimum values; graph sketches described in a table |
| 6 | Linking Equation and Graph | roots as x-intercepts |
| 7 | Common Problem Types | at least 3 `### Type N:` |
| 8 | Real-World Examples, Cross-Links | link [[05_Functions]] as the ม.4–ม.5 continuation |

- [ ] **quadratic equations (สมการกำลังสองตัวแปรเดียว)**: at least 4 match(es) of `สมการกำลังสอง|quadratic equation`
- [ ] **quadratic formula**: at least 1 match(es) of `\\frac\{-b|quadratic formula|สูตรกำลังสอง`
- [ ] **quadratic functions (ฟังก์ชันกำลังสอง)**: at least 3 match(es) of `ฟังก์ชันกำลังสอง|quadratic function`
- [ ] **parabola and vertex**: at least 4 match(es) of `พาราโบลา|parabola|จุดยอด|vertex`
- [ ] **worked problem types**: at least 3 match(es) of `^###\s*Type\s+\d`

---

## 7 | Deliverable D: `24_Systems_of_Linear_Equations`

**Title:** `# Systems of Linear Equations: ระบบสมการเชิงเส้นสองตัวแปร`

```yaml
standards: ["ค1.3 ม.3/3"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค1.3 ม.3/3` | ประยุกต์ใช้ระบบสมการเชิงเส้นสองตัวแปรในการแก้ปัญหาคณิตศาสตร์ |

> [!note]- Core content for ค1.3 ม.3 (สาระการเรียนรู้แกนกลาง)
> - อสมการเชิงเส้นตัวแปรเดียว
> - การแก้อสมการเชิงเส้นตัวแปรเดียว
> - การนำความรู้เกี่ยวกับการแก้อสมการ เชิงเส้นตัวแปรเดียวไปใช้ในการแก้ปัญหา
> **สมการกำลังสองตัวแปรเดียว**
> - สมการกำลังสองตัวแปรเดียว
> - การแก้สมการกำลังสองตัวแปรเดียว
> - การนำความรู้เกี่ยวกับการแก้สมการ กำลังสองตัวแปรเดียวไปใช้ในการแก้ปัญหา
> **ระบบสมการ**
> - ระบบสมการเชิงเส้นสองตัวแปร
> - การแก้ระบบสมการเชิงเส้นสองตัวแปร
> - การนำความรู้เกี่ยวกับการแก้ระบบ สมการเชิงเส้นสองตัวแปรไปใช้ ในการแก้ปัญหา

| # | Section | Must cover |
|---|---|---|
| 3 | What a System Is | two equations, one solution pair; one, none or infinitely many solutions shown by two lines |
| 4 | Solving by Graphing | intersection point; link [[16_Coordinate_Plane]] |
| 5 | Solving by Substitution and Elimination | step-by-step, with a mermaid flowchart for choosing a method |
| 6 | Word Problems | ticket prices, mixtures, ages, coins in baht |
| 7 | Common Problem Types | at least 3 `### Type N:` |
| 8 | Real-World Examples, Cross-Links | link [[04_Systems_of_Equations]] (three variables, ม.4 extension) and [[11_Matrices_and_Determinants]] (matrix methods, ม.5) |

- [ ] **systems of two-variable linear equations**: at least 4 match(es) of `ระบบสมการเชิงเส้นสองตัวแปร|system of (two )?linear equations|ระบบสมการ`
- [ ] **substitution method**: at least 2 match(es) of `การแทนค่า|substitution`
- [ ] **elimination method**: at least 2 match(es) of `การกำจัดตัวแปร|elimination`
- [ ] **graphical solution**: at least 3 match(es) of `กราฟ|graph`
- [ ] **worked problem types**: at least 3 match(es) of `^###\s*Type\s+\d`

---

## 8 | Acceptance Criteria

- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP01` → PASS
- [ ] Global gates G1–G8 in [[00_Mathematics_Improvement_Plan]] met
- [ ] Section 1 of each note lists only the grades that have indicators; the other bands carry the one-line "_No indicators…_" note
- [ ] Every worked example recomputed

## 9 | Hand-offs Expected (for MATH-WP08)

- `Mathematics - Overview`: replace the current-note links in the ค1.1 ม.1–ม.2, ค1.2 ม.2–ม.3 and ค1.3 ม.3 rows with the new notes; add them to the reverse index
- `00_Fundamental Mathematics - Overview`: add notes 21–24 to the concept areas

---

## 10 | Completion Report

_(Implementer fills this in. Format: [[01_Mathematics_Authoring_Spec]] §8.)_

## 11 | Audit Notes

_(Auditor only.)_
