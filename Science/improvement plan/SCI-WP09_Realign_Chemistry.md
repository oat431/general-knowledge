---
type: work-package
id: SCI-WP09
title: "Fundamental realignment: Chemistry (09–12)"
status: audited
priority: P1
closes: [F14, F10, F11]
depends: none
owner: "edu-agent/WP09"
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

| Note | Grades with indicators | Ranges section 1 must cite | Content rules |
|---|---|---|---|
| [[09_Matter_and_Properties]] | ป.1, ป.2, ป.3, ป.4, ป.5, ป.6, ม.1, ม.2, ม.3 | ว2.1 ป.1/1-2, ว2.1 ป.2/1-4, ว2.1 ป.3/1-2, ว2.1 ป.4/1-4, ว2.1 ป.5/1-2, ว2.1 ป.6/1, ว2.1 ม.1/4-6, ว2.1 ม.1/9-10, ว2.1 ม.2/1-6, ว2.1 ม.3/1-2 | polymers; ceramics; composites |
| [[10_Atoms_Elements_and_Compounds]] | ม.1 | ว2.1 ม.1/1-3, ว2.1 ม.1/7-8 | none |
| [[11_Chemical_Reactions]] | ป.5, ม.3 | ว2.1 ป.5/3-4, ว2.1 ม.3/3-5, ว2.1 ม.3/7-8 | none |
| [[12_Acids_Bases_and_Salts]] | ม.3 | ว2.1 ม.3/6 | none |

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

```yaml
standards: ["ว2.1 ป.1/1-2", "ว2.1 ป.2/1-4", "ว2.1 ป.3/1-2", "ว2.1 ป.4/1-4", "ว2.1 ป.5/1-2", "ว2.1 ป.6/1", "ว2.1 ม.1/4-6", "ว2.1 ม.1/9-10", "ว2.1 ม.2/1-6", "ว2.1 ม.3/1-2"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ว2.1 ป.1/1` | อธิบายสมบัติที่สังเกตได้ของวัสดุที่ใช้ทำวัตถุซึ่งทำจากวัสดุชนิดเดียวหรือหลายชนิดประกอบกันโดยใช้หลักฐานเชิงประจักษ์ |
| `ว2.1 ป.1/2` | ระบุชนิดของวัสดุและจัดกลุ่มวัสดุตามสมบัติที่สังเกตได้ |
| `ว2.1 ป.2/1` | เปรียบเทียบสมบัติการดูดซับน้ำของวัสดุโดยใช้หลักฐานเชิงประจักษ์ และระบุการนำสมบัติการดูดซับน้ำของวัสดุไปประยุกต์ใช้ในการทำวัตถุในชีวิตประจำวัน |
| `ว2.1 ป.2/2` | อธิบายสมบัติที่สังเกตได้ของวัสดุที่เกิดจากการนำวัสดุมาผสมกันโดยใช้หลักฐานเชิงประจักษ์ |
| `ว2.1 ป.2/3` | เปรียบเทียบสมบัติที่สังเกตได้ของวัสดุ เพื่อนำมาทำเป็นวัตถุในการใช้งานตามวัตถุประสงค์และอธิบายการนำวัสดุที่ใช้แล้วกลับมาใช้ใหม่โดยใช้หลักฐานเชิงประจักษ์ |
| `ว2.1 ป.2/4` | ตระหนักถึงประโยชน์ของการนำวัสดุที่ใช้แล้วกลับมาใช้ใหม่ โดยการนำวัสดุที่ใช้แล้วกลับมาใช้ใหม่ |
| `ว2.1 ป.3/1` | อธิบายว่าวัตถุประกอบขึ้นจากชิ้นส่วนย่อย ๆซึ่งสามารถแยกออกจากกันได้และประกอบกันเป็นวัตถุชิ้นใหม่ได้ โดยใช้หลักฐานเชิงประจักษ์ |
| `ว2.1 ป.3/2` | อธิบายการเปลี่ยนแปลงของวัสดุเมื่อทำให้ร้อนขึ้นหรือทำให้เย็นลง โดยใช้หลักฐานเชิงประจักษ์ |
| `ว2.1 ป.4/1` | เปรียบเทียบสมบัติทางกายภาพด้านความแข็งสภาพยืดหยุ่น การนำความร้อน และการนำไฟฟ้าของวัสดุโดยใช้หลักฐานเชิงประจักษ์จากการทดลองและระบุการนำสมบัติเรื่องความแข็งสภาพยืดหยุ่น การนำความร้อน และการนำไฟฟ้าของวัสดุไปใช้ในชีวิตประจำวันผ่านกระบวนการออกแบบชิ้นงาน |
| `ว2.1 ป.4/2` | แลกเปลี่ยนความคิดกับผู้อื่นโดยการอภิปรายเกี่ยวกับสมบัติทางกายภาพของวัสดุอย่างมีเหตุผลจากการทดลอง |
| `ว2.1 ป.4/3` | เปรียบเทียบสมบัติของสสารทั้ง ๓ สถานะ จากข้อมูลที่ได้จากการสังเกตมวล การต้องการที่อยู่รูปร่างและปริมาตรของสสาร |
| `ว2.1 ป.4/4` | ใช้เครื่องมือเพื่อวัดมวล และปริมาตรของสสารทั้ง ๓ สถานะ |
| `ว2.1 ป.5/1` | อธิบายการเปลี่ยนสถานะของสสาร เมื่อทำให้สสารร้อนขึ้นหรือเย็นลง โดยใช้หลักฐานเชิงประจักษ์ |
| `ว2.1 ป.5/2` | อธิบายการละลายของสารในน้ำ โดยใช้หลักฐานเชิงประจักษ์ |
| `ว2.1 ป.6/1` | อธิบายและเปรียบเทียบการแยกสารผสมโดยการหยิบออก การร่อน การใช้แม่เหล็กดึงดูดการรินออก การกรอง และการตกตะกอนโดยใช้หลักฐานเชิงประจักษ์ รวมทั้งระบุวิธีแก้ปัญหาในชีวิตประจำวันเกี่ยวกับการแยกสาร |
| `ว2.1 ม.1/4` | เปรียบเทียบจุดเดือด จุดหลอมเหลวของสารบริสุทธิ์และสารผสม โดยการวัดอุณหภูมิ เขียนกราฟแปลความหมายข้อมูลจากกราฟ หรือสารสนเทศ |
| `ว2.1 ม.1/5` | อธิบายและเปรียบเทียบความหนาแน่นของสารบริสุทธิ์และสารผสม |
| `ว2.1 ม.1/6` | ใช้เครื่องมือเพื่อวัดมวลและปริมาตรของสารบริสุทธิ์และสารผสม |
| `ว2.1 ม.1/9` | อธิบายและเปรียบเทียบการจัดเรียงอนุภาคแรงยึดเหนี่ยวระหว่างอนุภาค และการเคลื่อนที่ของอนุภาคของสสารชนิดเดียวกันในสถานะของแข็ง ของเหลว และแก๊ส โดยใช้แบบจำลอง |
| `ว2.1 ม.1/10` | อธิบายความสัมพันธ์ระหว่างพลังงานความร้อนกับการเปลี่ยนสถานะของสสาร โดยใช้หลักฐานเชิงประจักษ์และแบบจำลอง |
| `ว2.1 ม.2/1` | อธิบายการแยกสารผสมโดยการระเหยแห้งการตกผลึก การกลั่นอย่างง่ายโครมาโทกราฟีแบบกระดาษ การสกัดด้วยตัวทำละลาย โดยใช้หลักฐานเชิงประจักษ์ |
| `ว2.1 ม.2/2` | แยกสารโดยการระเหยแห้ง การตกผลึกการกลั่นอย่างง่าย โครมาโทกราฟีแบบกระดาษการสกัดด้วยตัวทำละลาย |
| `ว2.1 ม.2/3` | นำวิธีการแยกสารไปใช้แก้ปัญหาในชีวิตประจำวันโดยบูรณาการวิทยาศาสตร์ คณิตศาสตร์เทคโนโลยี และวิศวกรรมศาสตร์ |
| `ว2.1 ม.2/4` | ออกแบบการทดลองและทดลองในการอธิบายผลของชนิดตัวละลาย ชนิดตัวทำละลายอุณหภูมิที่มีต่อสภาพละลายได้ของสาร รวมทั้งอธิบายผลของความดันที่มีต่อสภาพละลายได้ของสาร โดยใช้สารสนเทศ |
| `ว2.1 ม.2/5` | ระบุปริมาณตัวละลายในสารละลาย ในหน่วยความเข้มข้นเป็นร้อยละ ปริมาตรต่อปริมาตรมวลต่อมวล และมวลต่อปริมาตร |
| `ว2.1 ม.2/6` | ตระหนักถึงความสำคัญของการนำความรู้เรื่องความเข้มข้นของสารไปใช้ โดยยกตัวอย่างการใช้สารละลายในชีวิตประจำวันอย่างถูกต้องและปลอดภัย |
| `ว2.1 ม.3/1` | ระบุสมบัติทางกายภาพและการใช้ประโยชน์วัสดุประเภทพอลิเมอร์ เซรามิก และวัสดุผสมโดยใช้หลักฐานเชิงประจักษ์ และสารสนเทศ |
| `ว2.1 ม.3/2` | ตระหนักถึงคุณค่าของการใช้วัสดุประเภทพอลิเมอร์ เซรามิก และวัสดุผสม โดยเสนอแนะแนวทางการใช้วัสดุอย่างประหยัดและคุ้มค่า |

**Thin-topic patch (F10):** Add a section **Materials: Polymers, Ceramics and Composites** (ว2.1 ม.3/1-2): physical properties, everyday uses, choosing and saving materials.

**Content rules:**

- [ ] **polymers**: at least 2 match(es) of `พอลิเมอร์|polymer`
- [ ] **ceramics**: at least 2 match(es) of `เซรามิก|ceramic`
- [ ] **composites**: at least 2 match(es) of `วัสดุผสม|composite`

---

## 5 | [[10_Atoms_Elements_and_Compounds]]

```yaml
standards: ["ว2.1 ม.1/1-3", "ว2.1 ม.1/7-8"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ว2.1 ม.1/1` | อธิบายสมบัติทางกายภาพบางประการของธาตุโลหะ อโลหะ และกึ่งโลหะ โดยใช้หลักฐานเชิงประจักษ์ที่ได้จากการสังเกตและการทดสอบและใช้สารสนเทศที่ได้จากแหล่งข้อมูลต่าง ๆรวมทั้งจัดกลุ่มธาตุเป็นโลหะ อโลหะ และกึ่งโลหะ |
| `ว2.1 ม.1/2` | วิเคราะห์ผลจากการใช้ธาตุโลหะ อโลหะ กึ่งโลหะและธาตุกัมมันตรังสี ที่มีต่อสิ่งมีชีวิต สิ่งแวดล้อมเศรษฐกิจและสังคม จากข้อมูลที่รวบรวมได้ |
| `ว2.1 ม.1/3` | ตระหนักถึงคุณค่าของการใช้ธาตุโลหะ อโลหะกึ่งโลหะ ธาตุกัมมันตรังสี โดยเสนอแนวทางการใช้ธาตุอย่างปลอดภัย คุ้มค่า |
| `ว2.1 ม.1/7` | อธิบายเกี่ยวกับความสัมพันธ์ระหว่างอะตอมธาตุ และสารประกอบ โดยใช้แบบจำลองและสารสนเทศ |
| `ว2.1 ม.1/8` | อธิบายโครงสร้างอะตอมที่ประกอบด้วยโปรตอน นิวตรอน และอิเล็กตรอน โดยใช้แบบจำลอง |

**Content rules:**

_No content rules beyond the global gates._

---

## 6 | [[11_Chemical_Reactions]]

```yaml
standards: ["ว2.1 ป.5/3-4", "ว2.1 ม.3/3-5", "ว2.1 ม.3/7-8"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ว2.1 ป.5/3` | วิเคราะห์การเปลี่ยนแปลงของสารเมื่อเกิดการเปลี่ยนแปลงทางเคมี โดยใช้หลักฐานเชิงประจักษ์ |
| `ว2.1 ป.5/4` | วิเคราะห์และระบุการเปลี่ยนแปลงที่ผันกลับได้และการเปลี่ยนแปลงที่ผันกลับไม่ได้ |
| `ว2.1 ม.3/3` | อธิบายการเกิดปฏิกิริยาเคมี รวมถึงการจัดเรียงตัวใหม่ของอะตอมเมื่อเกิดปฏิกิริยาเคมีโดยใช้แบบจำลองและสมการข้อความ |
| `ว2.1 ม.3/4` | อธิบายกฎทรงมวล โดยใช้หลักฐานเชิงประจักษ์ |
| `ว2.1 ม.3/5` | วิเคราะห์ปฏิกิริยาดูดความร้อน และปฏิกิริยาคายความร้อน จากการเปลี่ยนแปลงพลังงานความร้อนของปฏิกิริยา |
| `ว2.1 ม.3/7` | ระบุประโยชน์และโทษของปฏิกิริยาเคมีที่มีต่อสิ่งมีชีวิตและสิ่งแวดล้อม และยกตัวอย่างวิธีการป้องกันและแก้ปัญหาที่เกิดจากปฏิกิริยาเคมีที่พบในชีวิตประจำวัน จากการสืบค้นข้อมูล |
| `ว2.1 ม.3/8` | ออกแบบวิธีแก้ปัญหาในชีวิตประจำวัน โดยใช้ความรู้เกี่ยวกับปฏิกิริยาเคมีโดยบูรณาการวิทยาศาสตร์ คณิตศาสตร์เทคโนโลยี และวิศวกรรมศาสตร์ |

**Content rules:**

_No content rules beyond the global gates._

---

## 7 | [[12_Acids_Bases_and_Salts]]

```yaml
standards: ["ว2.1 ม.3/6"]
```

| Code | Official indicator (ตัวชี้วัด) |
|---|---|
| `ว2.1 ม.3/6` | อธิบายปฏิกิริยาการเกิดสนิมของเหล็ก ปฏิกิริยาของกรดกับโลหะ ปฏิกิริยาของกรดกับเบส และปฏิกิริยาของเบสกับโลหะ โดยใช้หลักฐานเชิงประจักษ์ และอธิบายปฏิกิริยาการเผาไหม้การเกิดฝนกรด การสังเคราะห์ด้วยแสง โดยใช้สารสนเทศ รวมทั้งเขียนสมการข้อความแสดงปฏิกิริยาดังกล่าว |

**Content rules:**

_No content rules beyond the global gates._

---

## 8 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP09` → PASS
- [ ] Global gates G1–G8 met; section 1 rows match the official grade of each indicator (auditor spot-checks every note in this WP)
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## 9 | Hand-offs Expected

- none for the baseline (the mapping already points to these notes); list any cross-links you want added to notes you do not own

---

## 10 | Completion Report

- **Owner:** edu-agent/WP09
- **Date:** 2026-11-25
- **Files created:** none
- **Files edited:**
  - `Science/Fundamental/09_Matter_and_Properties.md` (section 1 rebuilt with all 10 ranges across 9 grades; new section 7 "Materials: Polymers, Ceramics and Composites" with the ม.3/1-2 patch; separation table now labelled ป.6 vs ม.2; older grade claims in sections 3-6 corrected; enrichment labelled)
  - `Science/Fundamental/10_Atoms_Elements_and_Compounds.md` (section 1 rebuilt for ม.1 only, with the one-line no-indicator notes for ป.1-3, ป.4-6 and the ม.2/ม.3 line; new section 5 on metals, non-metals, metalloids, radioactive elements and safe use; periodic table and bonding moved to enrichment)
  - `Science/Fundamental/11_Chemical_Reactions.md` (section 1 rebuilt for ป.5 and ม.3; new section 3 on rearrangement and word equations, section 5 on conservation of mass with evidence, section 9 on benefits, harms and design; reaction types, balancing and rate labelled enrichment)
  - `Science/Fundamental/12_Acids_Bases_and_Salts.md` (section 1 rebuilt for ม.3 only; the seven indicator reactions now each have a section and a word equation: acid + metal, acid + base, base + metal, rusting, combustion, acid rain, photosynthesis; pH and property lists labelled enrichment; the CJK characters in the old pH sketch removed and replaced by a mermaid scale)
  - `Science/improvement plan/SCI-WP09_Realign_Chemistry.md` (this report, frontmatter status/owner)
- **Checker:** `--wp SCI-WP09` → `=== SCI-WP09: PASS (11 pass, 0 warn, 0 fail)`, exit code 0
- **Mermaid parsed:** yes (mermaid 11 + jsdom, `mermaid.parse()` on all 9 blocks in the four notes: 9/9 OK)
- **Hand-offs:**
  - `body-of-knowledge/02_Chemistry - Overview.md` (owned by SCI-WP13) can now link the four notes by grade band, since their section 1 is authoritative.
  - Note 10 marks ionic/covalent bonding as enrichment and points to the ม.4 course; whichever WP owns the ม.4 bonding note should link back to [[10_Atoms_Elements_and_Compounds]].
- **Open questions:**
  - The 2560 indicators do not name the pH scale, litmus/indicator tests, the periodic table groups, reaction-rate factors or reaction types. They are kept as labelled "(enrichment)" rather than deleted, per the brief's "no content deleted" rule.
  - `updated: 2026-11-25` was added to all four notes; `created` was left unchanged.
  - The `course_codes` on notes 10-12 still list the ม.1 codes (ว211, ว212, ว213) although those topics are now placed at ม.3 only; the spec §2 template gives every Fundamental note the full six-code list and the brief supplied no replacement, so they were left as they were. A follow-up could align the codes with the new grade placement.

## 11 | Audit Notes

**Audited 2026-11-25.** Checker PASS, 0 fail; gates G1-G8 verified. See [[knowledge_audit_20261125_science-standards-reaudit]] for the closure table and per-package verdict.
