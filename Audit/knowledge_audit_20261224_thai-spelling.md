---
title: "Thai spelling sweep, general-knowledge vault"
tags: [audit, thai, spelling, typo]
created: 2026-12-24
type: knowledge-audit
vault: "~/knowledge_base/general-knowledge"
audited_on: 2026-12-24
auditor: "Artificium (Journey writer hat)"
scope: "Thai spelling and character errors across all 730 notes; fixes applied"
---

# Thai spelling sweep, 2026-12-24

Started from one reported typo (`รังษี` for `รังสี` in `Science/Advance/Physics/21_Nuclear_Physics.md`). A full pass found about 25 more.

## Method

| Step | What it did |
|---|---|
| PyThaiNLP scan | 730 notes tokenized with `newmm`; every token missing from `thai_words` + `thai_orst_words` listed (443 at 3+ characters, 543 at 2+) |
| Wiktionary misspelling list | `ภาคผนวก:รายชื่อคำในภาษาไทยที่มักเขียนผิด` (1,250 wrong forms), hits filtered against longer real words |
| Character scan | tone mark before vowel, doubled marks, decomposed `ำ`, zero-width, Latin or foreign script inside a Thai word |
| Source check | Thai Wikipedia and Wiktionary API for every word that was not obvious |

## Fixed

### Typos

| Note | Was | Now |
|---|---|---|
| `Science/Advance/Physics/21_Nuclear_Physics.md:49-50` | กัมมันตรังษี, สารกัมมันตรังษี | กัมมันตรังสี |
| `Mathematics/Cheat_Sheet/01`–`06` (17 lines) | ควำ | ความ |
| `Science/Advance/Physics/19_Quantum_Physics.md:51` | ความถี่เกิดขอ้บ | ความถี่ขีดเริ่ม |
| `Science/Advance/Earth Science/01_Minerals_and_Rocks.md:119,163` | หินเนยส์ | หินไนส์ |
| `Science/Advance/Physics/23_Astrophysics_and_Cosmology.md:53,130` | มหาวิถีปะทุกำเดิง | บิกแบง |
| `Science/Advance/Biology/20_Bioethics.md:42` | อิสระภาพ | อิสรภาพ |
| `body-of-knowledge/Thai/การอ่าน/การอ่าน - ภาพรวม.md:60` | รู้เท่าทันสื่อ | รู้เท่าทันสื่อ |
| `Social Studies/05 Geography/07_Population_Geography.md:40` | พึ่งพิ่ง | พึ่งพิง |
| `Social Studies/02 Civics/09_Socialization.md:109` | อัลบักษณ์ดิจิทัล | อัตลักษณ์ดิจิทัล |
| `Student Development/` 3 notes (5 lines) | เหรัญญี | เหรัญญิก |
| `ภาษาไทย/หลักการใช้ภาษาไทย/04_คำนาม.md:117` | ภาพ/หนุาม | ภาพ/รูป |
| `ภาษาไทย/หลักการใช้ภาษาไทย/02_การสะกดคำ.md:84,104` | ทันฑฆาต, น้ำา | ทัณฑฆาต, น้ำ |

### Foreign characters inside Thai words

| Note | Was | Now |
|---|---|---|
| `Mathematics/Advance/11_Matrices_and_Determinants.md:47` | แอดจอينت (Arabic) | แอดจอยต์ |
| `Social Studies/02 Civics/10_Culture_and_Change.md:122` | ดิจิทัل (Arabic) | ดิจิทัล |
| `Social Studies/01 Religion/03_Other_Religions.md:121` | คุรุนาнак (Cyrillic) | คุรุนานัก |
| `Book/Sapiens_TH/06_Building_Pyramids.md:19` | แอกкад (Cyrillic) | แอกแคด |
| `Religions-Mythology/04_Judaism.md:28` | יִשְׂרָאֵל with a Thai ล | Hebrew only |
| `ภาษาไทย/.../สุนทรภู่/01_พระอภัยมณี.md:38` | นางผีเสื้อสmุทร | นางผีเสื้อสมุทร |
| `ภาษาไทย/หลักการใช้ภาษาไทย/14_การวิเคราะห์ประโยค.md:139` | เชื่อmความเลือกเอา | เชื่อมความเลือกเอา |
| `Social Studies/02 Civics/07_Social_Institutions.md:139` | 服务业 | บริการ |
| `English Skill/09 Vocabulary Building/28 Academic Word List.md:112` | 影响 / 结果 | กริยา / คำนาม |

### Teaching notes

| Note | Change |
|---|---|
| `ภาษาไทย/หลักการใช้ภาษาไทย/02_การสะกดคำ.md` | มาตราตัวสะกด examples corrected: ญาณ คุณ สาคร under -น, คุกกี้ under -ย, ดู under มาตราเป็น, รัก and กด for คำตรงมาตรา, อาจารย์ is มาตรา -น, หน้า spelled ห + น + า |
| `ภาษาไทย/การเขียน/02_การเขียนสะกดคำ.md` | "คำที่มักเขียนผิด" rows where wrong equaled right: อนุญาต → อนุญาต and สบาย → สบาย now read อนุญาติ and สะบาย |
| `ภาษาไทย/หลักการใช้ภาษาไทย/03_คำพ้อง.md` | placeholder row หนังสือ replaced with สระ; rows ไกล่/ไกล, ก้าว/การ, พาน/พ่าน (not homophones) replaced with จัน/จันทร์, กาน/การ, พัน/พันธ์; tone example rows corrected; duplicate มหาศาล มหาศาล and บรรทม บรรทม fixed; ปิติ → ปีติ |
| `ภาษาไทย/หลักการใช้ภาษาไทย/17_สำนวน สุภาษิต และคำพังเพย.md` | two tables rebuilt from Wiktionary-verified entries; 10 invented proverbs removed. **Then fully rebuilt** (round 3): 34 entries, meanings taken word for word from th.wiktionary.org; ที่มา table and มูลเหตุ diagram from th.wikipedia.org; see below |
| `Book/Sapiens_TH/20_The_End_of_Homo_Sapiens.md:13` | ไล่เรียง → ไล่เลียง |
| `Science/Advance/Chemistry/14` and `Science/Cheat_Sheet/02` | อัลเคน/อัลคีน/อัลไคน์ unified to แอลเคน/แอลคีน/แอลไคน์ (matches the overview and th.wikipedia) |
| `Science/Advance/Chemistry/14`–`20` | tables that started every row with a doubled pipe, and their mismatched separators, repaired: 192 rows and 24 separators |

## Removed as unverifiable

No hit on Wikipedia, Wiktionary or anywhere else:

- `ท้อพยุกษ์` (etymology of กรุงเทพฯ) in `04_ตำนานและเรื่องเล่าเมือง.md`, replaced with the sourced reading กรุงเทพมหานคร = กรุงแห่งเทพ + มหานคร
- `พุทธเษฐีย์` (claim attributed to King Taksin) in `07_Thonburi_Period.md`, replaced with neutral wording
- `น้ำใส้เหลว`, `น้ำขุยน้ำ`, `รู้กัน`, `กินข้าวร้อนๆ`, `ไก่เห็นตีนกง`, `น้ำตกใจคอ`, `สอนคนไม่ฉลาด`, `รู้จักเท้าหัว`, `สีซอให้คันทาย`, `คอยเหนื่อยคอยยาก` in `17_สำนวน สุภาษิต และคำพังเพย.md`

Round 2 left two small tables. Round 3 rebuilt the whole note from sources: 9 สุภาษิต, 15 คำพังเพย, 10 สำนวน, each meaning copied from its th.wiktionary.org page; a ที่มา table with the seven documented origins (นิทานอีสป, ทัททภชาดก, มหาเวสสันดรชาดก, เทียบคติจีน 对牛弹琴, แปลตรงตัวจากอังกฤษ); and the six มูลเหตุ categories from th.wikipedia.org สำนวนไทย. The dictionary definitions of สุภาษิต and สำนวน in คำนิยาม also come from Wiktionary. One typo in the Wiktionary text itself was corrected: its gloss for ไก่ได้พลอย reads `ไม้รู้คุณค่า`.

## Left alone on purpose

- `ควำ`, `ลััพ`, `ผลลััพธ์` quoted as bad examples inside `Audit/` and the two `improvement plan/` authoring specs
- `สะบาย`, `สอาด`, `อนุญาติ` in the left column of the "คำที่มักเขียนผิด" table (they are meant to be wrong)
- `น้ำา` in `03_คำพ้อง.md:54` was part of a wrong row, removed with the row
- transliterations: `เวเลนซ์` vs `เวเลนต์`, `เซนทริฟิวจ์`, `อินทรีย์วัตถุ`
- Hebrew, Chinese, Japanese, Sanskrit text that belongs in religion, philosophy and loanword notes
- `กัณฐ์`, `ฤทธิ` inside proper names and poetry quotations

## Verification

| Check | Result |
|---|---|
| Replacements applied with expected counts | all matched, 0 mismatches |
| Tone mark before vowel | 0 left |
| Zero width, decomposed `ำ` | 0 |
| Doubled marks | only the 2 intentional spec quotes |
| Foreign script inside a Thai token | only the deliberate Thai-Chinese pairs |
| PyThaiNLP unknown tokens | 543 → 529 |
| Tables in the 7 edited chemistry notes | 0 cell-count issues |
| Line endings | CRLF preserved, 0 stray LF lines |
| git | round 1: 29 files, 47/47 lines (taken by the 22:57 vault backup commit); round 2: 15 files, 264/268 lines; no whole-file rewrites |
| Backups | `cache/scratch/vault-backup-typo-fix/` holds the pre-edit copy of every file touched |

## Open

- The remaining 75 table cell-count warnings from `check_tables.py` are pre-existing and mostly math pipes inside cells (`|x|`), not this sweep.
- Skill `thai-typo-sweep` (vault category) holds the four scripts used here.
