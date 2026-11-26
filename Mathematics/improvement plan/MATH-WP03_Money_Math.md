---
type: work-package
id: MATH-WP03
title: "Money math: time and money (ป.2–ป.4), interest and the time value of money (ม.5)"
status: ready
priority: P2
closes: [F3, F4, F8]
depends: none
owner: ""
created: 2026-11-26
tags: [improvement-plan, mathematics, work-package]
---

# MATH-WP03: Money Math (เวลา เงิน ดอกเบี้ย และมูลค่าของเงิน)

> **Goal:** two new notes that families use every day: telling time and handling money at primary, and interest, present value and instalments at ม.5.
> **Closes:** F3 🟡 (money absent, time thin), F4 🟡 interest part, F8 for these notes · **Priority:** P2 · **Depends on:** none · **Size:** 2 new notes (7–14 KB each)
> **Read first:** [[01_Mathematics_Authoring_Spec]] · [[00_Mathematics_Improvement_Plan]]

---

## 1 | Why

The audit found only one money example (in [[06_Decimals]]), no telling-time or duration section, and 0 hits for present value, future value or annuity, although `ค1.3 ม.5/1` is a core indicator for **every** ม.5 student (audit F3, F4).

## 2 | Scope (files you own)

| File | Action | Indicators |
|---|---|---|
| `Mathematics/Fundamental/25_Time_and_Money.md` | **Create** | `ค2.1 ป.2/1`, `ค2.1 ป.3/1-2`, `ค2.1 ป.4/1` |
| `Mathematics/Advance/24_Interest_and_Time_Value_of_Money.md` | **Create** | `ค1.3 ม.5/1` |

Out of scope: [[13_Measurement]] (MATH-WP05), [[08_Percentages]] (MATH-WP04), other Advance notes (MATH-WP07).

## 3 | Read First

[[13_Measurement]] · [[06_Decimals]] · [[08_Percentages]] · [[06_Exponential_and_Logarithmic_Functions]] · [[08_Sequences_and_Series]]

---

## 4 | Deliverable A: `25_Time_and_Money` (Fundamental)

**Title:** `# Time and Money: เวลาและเงิน`

```yaml
standards: ["ค2.1 ป.2/1", "ค2.1 ป.3/1-2", "ค2.1 ป.4/1"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค2.1 ป.2/1` | แสดงวิธีหาคำตอบของโจทย์ปัญหาเกี่ยวกับเวลาที่มีหน่วยเดี่ยวและเป็นหน่วยเดียวกัน |
| `ค2.1 ป.3/1` | แสดงวิธีหาคำตอบของโจทย์ปัญหาเกี่ยวกับเงิน |
| `ค2.1 ป.3/2` | แสดงวิธีหาคำตอบของโจทย์ปัญหาเกี่ยวกับเวลา และระยะเวลา |
| `ค2.1 ป.4/1` | แสดงวิธีหาคำตอบของโจทย์ปัญหาเกี่ยวกับเวลา |

> [!note]- Core content for ค2.1 ป.2 (สาระการเรียนรู้แกนกลาง)
> - การบอกเวลาเป็นนาฬิกาและนาที (ช่วง ๕ นาที)
> - การบอกระยะเวลาเป็นชั่วโมง เป็นนาที
> - การเปรียบเทียบระยะเวลาเป็นชั่วโมง เป็นนาที
> - การอ่านปฏิทิน
> - การแก้โจทย์ปัญหาเกี่ยวกับเวลา
> **ความยาว**
> - การวัดความยาวเป็นเมตรและเซนติเมตร
> - การคาดคะเนความยาวเป็นเมตร
> - การเปรียบเทียบความยาวโดยใช้ ความสัมพันธ์ระหว่างเมตรกับเซนติเมตร
> - การแก้โจทย์ปัญหาเกี่ยวกับความยาว ที่มีหน่วยเป็นเมตรและเซนติเมตร
> **น้ำหนัก**
> - การวัดน้ำหนักเป็นกิโลกรัมและกรัม กิโลกรัมและขีด
> - การคาดคะเนน้ำหนักเป็นกิโลกรัม
> - การเปรียบเทียบน้ำหนักโดยใช้ความสัมพันธ์ ระหว่างกิโลกรัมกับกรัม กิโลกรัมกับขีด
> - การแก้โจทย์ปัญหาเกี่ยวกับน้ำหนักที่มี หน่วยเป็นกิโลกรัมและกรัม กิโลกรัมและขีด
> **ปริมาตรและความจุ**
> - การวัดปริมาตรและความจุโดยใช้หน่วย ที่ไม่ใช่หน่วยมาตรฐาน
> - การวัดปริมาตรและความจุเป็นช้อนชา ช้อนโต๊ะ ถ้วยตวง ลิตร
> - การเปรียบเทียบปริมาตรและความจุเป็น ช้อนชา ช้อนโต๊ะ ถ้วยตวง ลิตร
> - การแก้โจทย์ปัญหาเกี่ยวกับปริมาตรและ ความจุ ที่มีหน่วยเป็นช้อนชา ช้อนโต๊ะ ถ้วยตวง ลิตร
> **เงิน**

> [!note]- Core content for ค2.1 ป.3 (สาระการเรียนรู้แกนกลาง)
> - การบอกจำนวนเงินและเขียนแสดง จำนวนเงิน แบบใช้จุด
> - การเปรียบเทียบจำนวนเงินและการแลกเงิน
> - การอ่านและเขียนบันทึกรายรับ รายจ่าย
> - การแก้โจทย์ปัญหาเกี่ยวกับเงิน
> **เวลา**
> - การบอกเวลาเป็นนาฬิกาและนาที
> - การเขียนบอกเวลาโดยใช้มหัพภาค (.) หรือทวิภาค (:) และการอ่าน
> - การบอกระยะเวลาเป็นชั่วโมงและนาที
> - การเปรียบเทียบระยะเวลาโดยใช้ ความสัมพันธ์ระหว่างชั่วโมงกับนาที
> - การอ่านและการเขียนบันทึกกิจกรรม ที่ระบุเวลา
> - การแก้โจทย์ปัญหาเกี่ยวกับเวลาและ ระยะเวลา
> **ความยาว**
> - การวัดความยาวเป็นเซนติเมตรและ มิลลิเมตร เมตรและเซนติเมตร กิโลเมตรและเมตร
> - การเลือกเครื่องวัดความยาวที่เหมาะสม
> - การคาดคะเนความยาวเป็นเมตรและเป็น เซนติเมตร
> - การเปรียบเทียบความยาวโดยใช้ ความสัมพันธ์ระหว่างหน่วยความยาว
> - การแก้โจทย์ปัญหาเกี่ยวกับความยาว
> **น้ำหนัก**
> - การเลือกเครื่องชั่งที่เหมาะสม
> - การคาดคะเนน้ำหนักเป็นกิโลกรัมและเป็นขีด
> - การเปรียบเทียบน้ำหนักโดยใช้ความสัมพันธ์ ระหว่างกิโลกรัมกับกรัม เมตริกตันกับ กิโลกรัม
> - การแก้โจทย์ปัญหาเกี่ยวกับน้ำหนัก
> **ปริมาตรและความจุ**
> - การวัดปริมาตรและความจุเป็นลิตร และมิลลิลิตร
> - การเลือกเครื่องตวงที่เหมาะสม
> - การคาดคะเนปริมาตรและความจุเป็นลิตร
> - การเปรียบเทียบปริมาตรและความจุ โดยใช้ความสัมพันธ์ระหว่างลิตรกับมิลลิลิตร ช้อนชา ช้อนโต๊ะ ถ้วยตวงกับมิลลิลิตร
> - การแก้โจทย์ปัญหาเกี่ยวกับปริมาตรและ ความจุที่มีหน่วยเป็นลิตรและมิลลิลิตร
> **เวลา**

> [!note]- Core content for ค2.1 ป.4 (สาระการเรียนรู้แกนกลาง)
> - การบอกระยะเวลาเป็นวินาที นาที ชั่วโมง วัน สัปดาห์ เดือน ปี
> - การเปรียบเทียบระยะเวลาโดยใช้ ความสัมพันธ์ระหว่างหน่วยเวลา
> - การอ่านตารางเวลา
> - การแก้โจทย์ปัญหาเกี่ยวกับเวลา
> **การวัดและสร้างมุม**
> - การวัดขนาดของมุมโดยใช้โพรแทรกเตอร์
> - การสร้างมุมเมื่อกำหนดขนาดของมุม
> **รูปสี่เหลี่ยมมุมฉาก**
> - ความยาวรอบรูปของรูปสี่เหลี่ยมมุมฉาก
> - พื้นที่ของรูปสี่เหลี่ยมมุมฉาก
> - การแก้โจทย์ปัญหาเกี่ยวกับความยาว รอบรูป และพื้นที่ของรูปสี่เหลี่ยมมุมฉาก

| # | Section | Must cover |
|---|---|---|
| 1 | Grade Band Breakdown | ป.2, ป.3, ป.4 rows with codes; note that money and time also appear as background content at ป.1 (no indicator) |
| 3 | Telling Time | clock faces, hours and minutes, the 24-hour clock and Thai time-of-day words (โมง, ทุ่ม, ตี) |
| 4 | Duration and Time Problems | elapsed time across the hour; converting hours, minutes, seconds, days, weeks; reading a calendar (ปฏิทิน) |
| 5 | Thai Money | coins and banknotes (บาท, สตางค์: 25 and 50 สตางค์ coins; 1, 2, 5, 10 baht coins; 20 to 1,000 baht notes); writing amounts with a dot (12.50 บาท) |
| 6 | Money Problems | totals, change, comparing prices, budgeting pocket money |
| 7 | Common Problem Types | at least 3 `### Type N:` (elapsed time; change from a banknote; a two-step money problem) |
| 8 | Real-World Examples, Cross-Links | market shopping, school bus times, link [[06_Decimals]] for decimal money at ป.5–ป.6 |

- [ ] **baht and satang (บาท, สตางค์)**: at least 4 match(es) of `บาท`
- [ ] **satang**: at least 2 match(es) of `สตางค์`
- [ ] **coins and banknotes (เหรียญ, ธนบัตร)**: at least 2 match(es) of `เหรียญ|ธนบัตร|coin|banknote`
- [ ] **telling time (การบอกเวลา, นาฬิกา)**: at least 3 match(es) of `นาฬิกา|การบอกเวลา|clock`
- [ ] **duration (ระยะเวลา)**: at least 2 match(es) of `ระยะเวลา|duration|elapsed`
- [ ] **calendar (ปฏิทิน)**: at least 1 match(es) of `ปฏิทิน|calendar`
- [ ] **worked problem types**: at least 3 match(es) of `^###\s*Type\s+\d`

---

## 5 | Deliverable B: `24_Interest_and_Time_Value_of_Money` (Advance)

**Path:** `Mathematics/Advance/24_Interest_and_Time_Value_of_Money.md`
**Title:** `# Interest and the Time Value of Money: ดอกเบี้ยและมูลค่าของเงิน`

Advance template; this note has a core indicator and no additional outcome, so its year comes from the core grade (ม.5) and section 1 has one `### ม.5 (ค302)` heading that cites `ค1.3 ม.5/1`.

```yaml
standards: ["ค1.3 ม.5/1"]
outcomes: []
course_codes: ["ค302"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ค1.3 ม.5/1` | เข้าใจและใช้ความรู้เกี่ยวกับดอกเบี้ย และมูลค่าของเงินในการแก้ปัญหา |

> [!note]- Core content for ค1.3 ม.5 (สาระการเรียนรู้แกนกลาง)
> - ดอกเบี้ย
> - มูลค่าของเงิน
> - ค่ารายงวด

| # | Section | Must cover |
|---|---|---|
| 1 | Course Coverage | `### ม.5 (ค302)` citing `ค1.3 ม.5/1`; say this is a core course topic for every student |
| 2 | Key Terminology | เงินต้น, ดอกเบี้ย, อัตราดอกเบี้ย, ดอกเบี้ยคงต้น, ดอกเบี้ยทบต้น, มูลค่าปัจจุบัน, มูลค่าอนาคต, ค่างวด |
| 3 | Simple and Compound Interest | $I = Prt$; $A = P(1 + r)^n$ and compounding $k$ times a year; effective rate |
| 4 | Future Value and Present Value | moving money through time; discounting $P = \frac{A}{(1 + r)^n}$ |
| 5 | Annuities and Instalments | future value of regular deposits; present value of regular payments; loan instalments (ค่างวด) as a geometric series, linking [[08_Sequences_and_Series]] |
| 6 | Decisions with Money | comparing savings plans, buying in cash vs instalments, the cost of a loan; Thai examples (a savings account, a motorcycle on instalments, a student loan from กยศ.) without recommending products |
| 7 | Common Problem Types | at least 4 `### Type N:` with numbers that recompute |
| 8 | Cross-Links | [[08_Percentages]], [[06_Exponential_and_Logarithmic_Functions]], [[08_Sequences_and_Series]] |

- [ ] **simple interest (ดอกเบี้ยคงต้น)**: at least 2 match(es) of `ดอกเบี้ยคงต้น|simple interest`
- [ ] **compound interest (ดอกเบี้ยทบต้น)**: at least 3 match(es) of `ดอกเบี้ยทบต้น|compound interest`
- [ ] **present value (มูลค่าปัจจุบัน)**: at least 3 match(es) of `มูลค่าปัจจุบัน|present value`
- [ ] **future value (มูลค่าอนาคต)**: at least 3 match(es) of `มูลค่าอนาคต|future value`
- [ ] **annuity and instalments (ค่างวด)**: at least 3 match(es) of `ค่างวด|annuity|installment|instalment`
- [ ] **worked problem types**: at least 4 match(es) of `^###\s*Type\s+\d`

---

## 6 | Acceptance Criteria

- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP03` → PASS
- [ ] Global gates G1–G8 met; Thai coin and note denominations correct; every financial calculation recomputed
- [ ] No financial advice or named commercial products

## 7 | Hand-offs Expected (for MATH-WP08)

- `Mathematics - Overview`: ค2.1 ป.2–ป.4 and ค1.3 ม.5 rows → the new notes; reverse index
- `00_Fundamental Mathematics - Overview`: add note 25; `01_Advance Mathematics (Sci-Math) - Overview`: add note 24

---

## 8 | Completion Report

_(Implementer fills this in. Format: [[01_Mathematics_Authoring_Spec]] §8.)_

## 9 | Audit Notes

_(Auditor only.)_
