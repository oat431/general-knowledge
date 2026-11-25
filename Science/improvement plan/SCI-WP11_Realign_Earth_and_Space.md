---
type: work-package
id: SCI-WP11
title: "Fundamental realignment: Earth, Space and Process Skills (01, 19–21)"
status: audited
priority: P1
closes: [F14, F10, F11]
depends: none
owner: "edu-agent/WP11"
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP11: Fundamental realignment: Earth, Space and Process Skills (01, 19–21)

> **Goal:** put every topic in the three earth and space notes (19–21) and the cross-cutting Scientific Method note (01) into the grade where the official 2560 indicators place it, cite the indicator codes, and patch the thin topics.
> **Closes:** F14 🔴 (grade placement) for these notes, F10 🟢 (2 thin topic patches), F11 · **Priority:** P1 · **Depends on:** none · **Size:** 4 note edits
> **Read first:** [[01_Science_Authoring_Spec]] §2 (section 1 rules) · [[00_Science_Improvement_Plan]] · audit §8.1 in [[knowledge_audit_20261122_science-standards]]

---

## 1 | Why

The audit sampled 7 Fundamental notes and found **all 7** place topics in the wrong school year (F14), e.g. Ohm's law at ม.1 instead of ม.3. A parent following the note would talk about the wrong topic for the child's year. Rebuilding section 1 from the official indicators fixes this and makes the note traceable.

## 2 | Scope (files you own)

| Note | Grades with indicators | Ranges section 1 must cite | Content rules |
|---|---|---|---|
| [[01_Scientific_Method]] | none (cross-cutting) | [] | none |
| [[19_Rocks_Minerals_Soil]] | ป.1, ป.2, ป.6, ม.2 | ว3.2 ป.1/1, ว3.2 ป.2/1-2, ว3.2 ป.6/1-3, ว3.2 ป.6/6-7, ว3.2 ม.2/4-7, ว3.2 ม.2/10 | none |
| [[20_Weather_and_Climate]] | ป.3, ป.5, ป.6, ม.1, ม.2 | ว2.2 ม.1/1, ว3.2 ป.3/1-4, ว3.2 ป.5/1-5, ว3.2 ป.6/4-5, ว3.2 ป.6/8-9, ว3.2 ม.1/1-7, ว3.2 ม.2/8-9 | weather forecasting |
| [[21_Solar_System_and_Astronomy]] | ป.1, ป.3, ป.4, ป.5, ป.6, ม.3 | ว3.1 ป.1/1-2, ว3.1 ป.3/1-3, ว3.1 ป.4/1-3, ว3.1 ป.5/1-2, ว3.1 ป.6/1-2, ว3.1 ม.3/1-4 | star map |

All are existing notes: **edit, do not recreate**. Keep sections 2 onward unless a grade mention there is now wrong.

## 3 | Method (per note)

1. Read the note's indicator table below (official Thai text).
2. Rewrite **"## 1 | Grade Band Breakdown"** in the new format ([[01_Science_Authoring_Spec]] §2): one row per grade that has indicators, with the code range in the **Indicators** column, Scope and Key Skills taken from what the indicators ask for. Grades with no indicators get the one-line "_No indicators…_" note in their band.
3. Search sections 3+ for grade mentions (`ป.`, `ม.`) and fix any that contradict the table.
4. Content the indicators do **not** ask for may stay in sections 3+, labelled "(enrichment)"; it must not appear as a grade row in section 1.
5. Add the frontmatter fields (`standards`, `updated`).
6. Apply the thin-topic patch if the note has one.
7. Run `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP11`.

---

## 4 | [[01_Scientific_Method]]

```yaml
standards: []
```

_No core indicators are homed in this note._

**Note:** no indicators are homed here (process skills run through every standard). Set `standards: []`, keep section 1 as a grade-band summary of the science process skills (ทักษะกระบวนการทางวิทยาศาสตร์), and make sure it does not contradict the other notes' grade rows.

**Content rules:**

_No content rules beyond the global gates._

---

## 5 | [[19_Rocks_Minerals_Soil]]

```yaml
standards: ["ว3.2 ป.1/1", "ว3.2 ป.2/1-2", "ว3.2 ป.6/1-3", "ว3.2 ป.6/6-7", "ว3.2 ม.2/4-7", "ว3.2 ม.2/10"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ว3.2 ป.1/1` | อธิบายลักษณะภายนอกของหิน จากลักษณะเฉพาะตัวที่สังเกตได้ |
| `ว3.2 ป.2/1` | ระบุส่วนประกอบของดิน และจำแนกชนิดของดินโดยใช้ลักษณะเนื้อดินและการจับตัวเป็นเกณฑ์ |
| `ว3.2 ป.2/2` | อธิบายการใช้ประโยชน์จากดิน จากข้อมูลที่รวบรวมได้ |
| `ว3.2 ป.6/1` | เปรียบเทียบกระบวนการเกิดหินอัคนีหินตะกอน และหินแปร และอธิบายวัฏจักรหินจากแบบจำลอง |
| `ว3.2 ป.6/2` | บรรยายและยกตัวอย่างการใช้ประโยชน์ของหินและแร่ในชีวิตประจำวันจากข้อมูลที่รวบรวมได้ |
| `ว3.2 ป.6/3` | สร้างแบบจำลองที่อธิบายการเกิดซากดึกดำบรรพ์และคาดคะเนสภาพแวดล้อมในอดีตของซากดึกดำบรรพ์ |
| `ว3.2 ป.6/6` | บรรยายลักษณะและผลกระทบของน้ำท่วมการกัดเซาะชายฝั่ง ดินถล่ม แผ่นดินไหว สึนามิ |
| `ว3.2 ป.6/7` | ตระหนักถึงผลกระทบของภัยธรรมชาติและธรณีพิบัติภัย โดยนำเสนอแนวทางในการเฝ้าระวังและปฏิบัติตนให้ปลอดภัยจากภัยธรรมชาติและธรณีพิบัติภัยที่อาจเกิดในท้องถิ่น |
| `ว3.2 ม.2/4` | สร้างแบบจำลองที่อธิบายโครงสร้างภายในโลกตามองค์ประกอบทางเคมีจากข้อมูลที่รวบรวมได้ |
| `ว3.2 ม.2/5` | อธิบายกระบวนการผุพังอยู่กับที่ การกร่อนและการสะสมตัวของตะกอนจากแบบจำลองรวมทั้งยกตัวอย่างผลของกระบวนการดังกล่าวที่ทำให้ผิวโลกเกิดการเปลี่ยนแปลง |
| `ว3.2 ม.2/6` | อธิบายลักษณะของชั้นหน้าตัดดินและกระบวนการเกิดดิน จากแบบจำลอง รวมทั้งระบุปัจจัยที่ทำให้ดินมีลักษณะและสมบัติแตกต่างกัน |
| `ว3.2 ม.2/7` | ตรวจวัดสมบัติบางประการของดิน โดยใช้เครื่องมือที่เหมาะสมและนำเสนอแนวทางการใช้ประโยชน์ดินจากข้อมูลสมบัติของดิน |
| `ว3.2 ม.2/10` | สร้างแบบจำลองที่อธิบายกระบวนการเกิดและผลกระทบของน้ำท่วม การกัดเซาะชายฝั่งดินถล่ม หลุมยุบ แผ่นดินทรุด |

**Content rules:**

_No content rules beyond the global gates._

---

## 6 | [[20_Weather_and_Climate]]

```yaml
standards: ["ว2.2 ม.1/1", "ว3.2 ป.3/1-4", "ว3.2 ป.5/1-5", "ว3.2 ป.6/4-5", "ว3.2 ป.6/8-9", "ว3.2 ม.1/1-7", "ว3.2 ม.2/8-9"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ว2.2 ม.1/1` | สร้างแบบจำลองที่อธิบายความสัมพันธ์ระหว่างความดันอากาศกับความสูงจากพื้นโลก |
| `ว3.2 ป.3/1` | ระบุส่วนประกอบของอากาศ บรรยายความสำคัญของอากาศ และผลกระทบของมลพิษทางอากาศต่อสิ่งมีชีวิต จากข้อมูลที่รวบรวมได้ |
| `ว3.2 ป.3/2` | ตระหนักถึงความสำคัญของอากาศ โดยนำเสนอแนวทางการปฏิบัติตนในการลดการเกิดมลพิษทางอากาศ |
| `ว3.2 ป.3/3` | อธิบายการเกิดลมจากหลักฐานเชิงประจักษ์ |
| `ว3.2 ป.3/4` | บรรยายประโยชน์และโทษของลม จากข้อมูลที่รวบรวมได้ |
| `ว3.2 ป.5/1` | เปรียบเทียบปริมาณน้ำในแต่ละแหล่ง และระบุปริมาณน้ำที่มนุษย์สามารถนำมาใช้ประโยชน์ได้จากข้อมูลที่รวบรวมได้ |
| `ว3.2 ป.5/2` | ตระหนักถึงคุณค่าของน้ำโดยนำเสนอแนวทางการใช้น้ำอย่างประหยัดและการอนุรักษ์น้ำ |
| `ว3.2 ป.5/3` | สร้างแบบจำลองที่อธิบายการหมุนเวียนของน้ำในวัฏจักรน้ำ |
| `ว3.2 ป.5/4` | เปรียบเทียบกระบวนการเกิดเมฆ หมอก น้ำค้างและน้ำค้างแข็ง จากแบบจำลอง |
| `ว3.2 ป.5/5` | เปรียบเทียบกระบวนการเกิดฝน หิมะ และลูกเห็บ จากข้อมูลที่รวบรวมได้ |
| `ว3.2 ป.6/4` | เปรียบเทียบการเกิดลมบก ลมทะเล และมรสุมรวมทั้งอธิบายผลที่มีต่อสิ่งมีชีวิตและสิ่งแวดล้อมจากแบบจำลอง |
| `ว3.2 ป.6/5` | อธิบายผลของมรสุมต่อการเกิดฤดูของประเทศไทยจากข้อมูลที่รวบรวมได้ |
| `ว3.2 ป.6/8` | สร้างแบบจำลองที่อธิบายการเกิดปรากฏการณ์เรือนกระจก และผลของปรากฏการณ์เรือนกระจกต่อสิ่งมีชีวิต |
| `ว3.2 ป.6/9` | ตระหนักถึงผลกระทบของปรากฏการณ์เรือนกระจก โดยนำเสนอแนวทางการปฏิบัติตนเพื่อลดกิจกรรมที่ก่อให้เกิดแก๊สเรือนกระจก |
| `ว3.2 ม.1/1` | สร้างแบบจำลองที่อธิบายการแบ่งชั้นบรรยากาศและเปรียบเทียบประโยชน์ของบรรยากาศแต่ละชั้น |
| `ว3.2 ม.1/2` | อธิบายปัจจัยที่มีผลต่อการเปลี่ยนแปลงองค์ประกอบของลมฟ้าอากาศ จากข้อมูลที่รวบรวมได้ |
| `ว3.2 ม.1/3` | เปรียบเทียบกระบวนการเกิดพายุ ฝนฟ้าคะนองและพายุหมุนเขตร้อน และผลที่มีต่อสิ่งมีชีวิตและสิ่งแวดล้อม รวมทั้งนำเสนอแนวทางการปฏิบัติตนให้เหมาะสมและปลอดภัย |
| `ว3.2 ม.1/4` | อธิบายการพยากรณ์อากาศ และพยากรณ์อากาศอย่างง่ายจากข้อมูลที่รวบรวมได้ |
| `ว3.2 ม.1/5` | ตระหนักถึงคุณค่าของการพยากรณ์อากาศโดยนำเสนอแนวทางการปฏิบัติตนและการใช้ประโยชน์จากคำพยากรณ์อากาศ |
| `ว3.2 ม.1/6` | อธิบายสถานการณ์และผลกระทบการเปลี่ยนแปลงภูมิอากาศโลกจากข้อมูลที่รวบรวมได้ |
| `ว3.2 ม.1/7` | ตระหนักถึงผลกระทบของการเปลี่ยนแปลงภูมิอากาศโลก โดยนำเสนอแนวทางการปฏิบัติตนภายใต้การเปลี่ยนแปลงภูมิอากาศโลก |
| `ว3.2 ม.2/8` | อธิบายปัจจัยและกระบวนการเกิดแหล่งน้ำผิวดินและแหล่งน้ำใต้ดิน จากแบบจำลอง |
| `ว3.2 ม.2/9` | สร้างแบบจำลองที่อธิบายการใช้น้ำ และนำเสนอแนวทางการใช้น้ำอย่างยั่งยืนในท้องถิ่นของตนเอง |

**Thin-topic patch (F10):** Add **weather forecasting** (ว3.2 ม.1/4-5): how the Thai Meteorological Department forecasts, reading a forecast, making a simple forecast from collected data.

**Content rules:**

- [ ] **weather forecasting**: at least 2 match(es) of `พยากรณ์อากาศ|weather forecast`

---

## 7 | [[21_Solar_System_and_Astronomy]]

```yaml
standards: ["ว3.1 ป.1/1-2", "ว3.1 ป.3/1-3", "ว3.1 ป.4/1-3", "ว3.1 ป.5/1-2", "ว3.1 ป.6/1-2", "ว3.1 ม.3/1-4"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ว3.1 ป.1/1` | ระบุดาวที่ปรากฏบนท้องฟ้าในเวลากลางวันและกลางคืนจากข้อมูลที่รวบรวมได้ |
| `ว3.1 ป.1/2` | อธิบายสาเหตุที่มองไม่เห็นดาวส่วนใหญ่ในเวลากลางวันจากหลักฐานเชิงประจักษ์ |
| `ว3.1 ป.3/1` | อธิบายแบบรูปเส้นทางการขึ้นและตก ของดวงอาทิตย์โดยใช้หลักฐานเชิงประจักษ์ |
| `ว3.1 ป.3/2` | อธิบายสาเหตุการเกิดปรากฏการณ์การขึ้นและตกของดวงอาทิตย์ การเกิดกลางวันกลางคืนและการกำหนดทิศ โดยใช้แบบจำลอง |
| `ว3.1 ป.3/3` | ตระหนักถึงความสำคัญของดวงอาทิตย์ โดยบรรยายประโยชน์ของดวงอาทิตย์ต่อสิ่งมีชีวิต |
| `ว3.1 ป.4/1` | อธิบายแบบรูปเส้นทางการขึ้นและตกของดวงจันทร์ โดยใช้หลักฐานเชิงประจักษ์ |
| `ว3.1 ป.4/2` | สร้างแบบจำลองที่อธิบายแบบรูปการเปลี่ยนแปลงรูปร่างปรากฏของดวงจันทร์และพยากรณ์รูปร่างปรากฏของดวงจันทร์ |
| `ว3.1 ป.4/3` | สร้างแบบจำลองแสดงองค์ประกอบของระบบสุริยะ และอธิบายเปรียบเทียบคาบการโคจรของดาวเคราะห์ต่าง ๆ จากแบบจำลอง |
| `ว3.1 ป.5/1` | เปรียบเทียบความแตกต่างของดาวเคราะห์และดาวฤกษ์จากแบบจำลอง |
| `ว3.1 ป.5/2` | ใช้แผนที่ดาวระบุตำแหน่งและเส้นทางการขึ้นและตกของกลุ่มดาวฤกษ์บนท้องฟ้า และอธิบายแบบรูปเส้นทางการขึ้นและตกของกลุ่มดาวฤกษ์บนท้องฟ้าในรอบปี |
| `ว3.1 ป.6/1` | สร้างแบบจำลองที่อธิบายการเกิด และเปรียบเทียบปรากฏการณ์สุริยุปราคาและจันทรุปราคา |
| `ว3.1 ป.6/2` | อธิบายพัฒนาการของเทคโนโลยีอวกาศ และยกตัวอย่างการนำเทคโนโลยีอวกาศมาใช้ประโยชน์ในชีวิตประจำวัน จากข้อมูลที่รวบรวมได้ |
| `ว3.1 ม.3/1` | อธิบายการโคจรของดาวเคราะห์รอบดวงอาทิตย์ด้วยแรงโน้มถ่วงจากสมการF = (Gm1m2)/r2 |
| `ว3.1 ม.3/2` | สร้างแบบจำลองที่อธิบายการเกิดฤดู และการเคลื่อนที่ปรากฏของดวงอาทิตย์ |
| `ว3.1 ม.3/3` | สร้างแบบจำลองที่อธิบายการเกิดข้างขึ้นข้างแรม การเปลี่ยนแปลงเวลาการขึ้นและตกของดวงจันทร์ และการเกิดน้ำขึ้นน้ำลง |
| `ว3.1 ม.3/4` | อธิบายการใช้ประโยชน์ของเทคโนโลยีอวกาศและยกตัวอย่างความก้าวหน้าของโครงการสำรวจอวกาศ จากข้อมูลที่รวบรวมได้ |

**Thin-topic patch (F10):** Add **using a star map** to find constellations and their rising and setting paths (ว3.1 ป.5/2).

**Content rules:**

- [ ] **star map**: at least 1 match(es) of `แผนที่ดาว|star map|planisphere`

---

## 8 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP11` → PASS
- [ ] Global gates G1–G8 met; section 1 rows match the official grade of each indicator (auditor spot-checks every note in this WP)
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## 9 | Hand-offs Expected

- none for the baseline (the mapping already points to these notes); list any cross-links you want added to notes you do not own

---

## 10 | Completion Report

- **Owner:** edu-agent/WP11
- **Date:** 2026-11-25
- **Files created:** none
- **Files edited:** `Science/Fundamental/01_Scientific_Method.md`, `Science/Fundamental/19_Rocks_Minerals_Soil.md`, `Science/Fundamental/20_Weather_and_Climate.md`, `Science/Fundamental/21_Solar_System_and_Astronomy.md`
- **Checker:** `--wp SCI-WP11` → PASS (9 pass, 0 warn, 0 fail)
- **Mermaid parsed:** yes (11 blocks, `mermaid.parse()` on Node 24 with mermaid + jsdom, 11/11 OK)
- **Hand-offs:** `Science/Advance/Earth Science/09_Solar_System_and_Astronomy.md` still labels its coverage `ม.4-ม.5 (ว341, elective)` although audit §8.2 places Earth Science 09 at ม.6. 21 cites `ว3.1 ม.6/4-7` in prose only and adds no wikilink to that note until its section 1 is rebuilt (SCI-WP13). No other note needs a change for this WP: 19, 20 and 21 link only to notes that already exist.
- **Open questions:**
  - 01 homes no indicators, so section 1 is kept as a 3-column process-skill summary (Grade | Scope | Key Skills) with an explicit `standards: []` note, rather than a 4-column table with an empty Indicators column. If the auditor prefers the 4-column shape with "cross-cutting" in the Indicators cell, it is one word per row.
  - 19, 20 and 21 grew (19: 9.6 to 17.4 KB; 20: 8.6 to 20.2 KB; 21: 10.7 to 20.6 KB). No original section or paragraph was deleted; the growth is content for indicators that had no body text at all (19: fossils, geohazards, Earth's interior, soil measurement; 20: air and wind, water sources, storms, forecasting; 21: the day sky, the star map, gravity, tides). If the length ratio is treated as a hard gate, the sections labelled (enrichment) are the ones to trim first.
  - Enrichment labelling: 19 §4 (Mohs and identification tests) and §8's magnetic-field sentence, 20 §11 to §12 (climate factors, instruments), 21 §9 to §11 (star life cycle, distances, galaxies). The 21 material is core ม.6 (`ว3.1 ม.6/4-7`), not outside the curriculum.
  - Thin-topic patches: 20 §9 "Weather Forecasting" (ว3.2 ม.1/4-5: TMD data and models, reading a forecast, making and checking a simple forecast, why it matters) and 21 §6 "Using a Star Map" (ว3.1 ป.5/2: planisphere use, tracing a constellation's yearly path, planets against stars).
  - One ASCII block (19 §5.3 soil profile) was converted to a quoted-label `flowchart TD`; the existing `graph` diagrams were left as they were.

## 11 | Audit Notes

**Audited 2026-11-25.** Checker PASS, 0 fail; gates G1-G8 verified. See [[knowledge_audit_20261125_science-standards-reaudit]] for the closure table and per-package verdict.
