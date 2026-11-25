---
type: work-package
id: SCI-WP05
title: "Earth: Celestial Sphere and Timekeeping"
status: audited
priority: P2
closes: [F7, F11]
depends: none
owner: "edu-agent/WP05"
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP05: Earth: Celestial Sphere and Timekeeping (ทรงกลมฟ้าและการบอกเวลา)

> **Goal:** create the positional-astronomy note for ม.6 Earth, Astronomy and Space.
> **Closes:** F7 🟡 (Advance part; the ป.5 star-map patch is in SCI-WP11) · **Priority:** P2 · **Depends on:** none · **Size:** 1 new note (8–14 KB)
> **Read first:** [[01_Science_Authoring_Spec]] · [[09_Solar_System_and_Astronomy]] · [[23_Astrophysics_and_Cosmology]] · [[21_Solar_System_and_Astronomy]]

---

## 1 | Why

0 hits for celestial sphere, solar time, parallax (official Thai spelling แพรัลแลกซ์) or star maps anywhere in the vault (F7).

## 2 | Scope

| File | Action |
|---|---|
| `Science/Advance/Earth Science/11_Celestial_Sphere_and_Timekeeping.md` | **Create** |

## 3 | Official Outcomes to Cover

This note owns outcomes **8, 13–17 and 19** of the cell; the rest stay in [[09_Solar_System_and_Astronomy]] and [[23_Astrophysics_and_Cosmology]].

| Code | Official learning outcome (ผลการเรียนรู้) |
|---|---|
| `โลก ม.6 G3/8` | อธิบายวิธีการหาระยะทางของดาวฤกษ์ด้วยหลักการแพรัลแลกซ์ พร้อมคำนวณหาระยะทางของดาวฤกษ์ |

| Code | Official learning outcome (ผลการเรียนรู้) |
|---|---|
| `โลก ม.6 G3/13` | สร้างแบบจำลองทรงกลมฟ้า สังเกต และเชื่อมโยงจุดและเส้นสำคัญของแบบจำลองทรงกลมฟ้ากับท้องฟ้าจริง และอธิบายการระบุพิกัดของดาวในระบบขอบฟ้า และระบบศูนย์สูตร |
| `โลก ม.6 G3/14` | สังเกตท้องฟ้า และอธิบายเส้นทางการขึ้นการตกของดวงอาทิตย์และดาวฤกษ์ |
| `โลก ม.6 G3/15` | อธิบายเวลาสุริยคติปรากฏ โดยรวบรวมข้อมูลและเปรียบเทียบเวลาขณะที่ดวงอาทิตย์ผ่านเมริเดียนของผู้สังเกตในแต่ละวัน |
| `โลก ม.6 G3/16` | อธิบายเวลาสุริยคติปานกลาง และการเปรียบเทียบเวลาของแต่ละเขตเวลาบนโลก |
| `โลก ม.6 G3/17` | อธิบายมุมห่างที่สัมพันธ์กับตำแหน่งในวงโคจร และอธิบายเชื่อมโยงกับตำแหน่งปรากฏของดาวเคราะห์ที่สังเกตได้จากโลก |

| Code | Official learning outcome (ผลการเรียนรู้) |
|---|---|
| `โลก ม.6 G3/19` | สืบค้นข้อมูล ออกแบบ และนำเสนอกิจกรรมการสังเกตดาวบนท้องฟ้าด้วยตาเปล่า และ/หรือกล้องโทรทรรศน์ |

## 4 | Deliverable

**Title:** `# Celestial Sphere and Timekeeping: ทรงกลมฟ้าและการบอกเวลา`

```yaml
standards: []
outcomes: ["โลก ม.6 G3"]
course_codes: ["ว343"]
```

| # | Section | Must cover |
|---|---|---|
| 1 | Course Coverage | `### ม.6 (ว343)` |
| 2 | Key Terminology | ทรงกลมฟ้า, ขอบฟ้า, จุดเหนือศีรษะ, เมริเดียน, มุมเงย, มุมทิศ, เส้นศูนย์สูตรฟ้า, ไรต์แอสเซนชัน, เดคลิเนชัน, สุริยวิถี, มุมห่าง, แพรัลแลกซ์, พาร์เซก |
| 3 | The Celestial Sphere Model | why the model works; key points and lines; mermaid or table of the parts |
| 4 | Coordinate Systems | horizon system (altitude, azimuth) and equatorial system (RA, Dec); converting by observer latitude; the pole star's altitude equals latitude (Bangkok about 13.7° N) |
| 5 | Daily Paths of the Sun and Stars | rising and setting paths by latitude and season; circumpolar stars; what a Thai observer sees |
| 6 | Telling Time by the Sun | apparent solar time, the meridian transit, mean solar time, equation of time, sundials |
| 7 | Time Zones | standard meridians, Thailand UTC+7 on 105° E, the date line |
| 8 | Planets' Apparent Positions | elongation, greatest elongation of Mercury and Venus, conjunction and opposition |
| 9 | Stellar Distance by Parallax | $d\,(\text{pc}) = 1 / p\,(\text{arcsec})$, parsec vs light-year, limits of the method |
| 10 | Star Maps and an Observing Plan | using a star map or planisphere; designing a naked-eye or telescope observing activity (outcome 19) |
| 11 | Common Problem Types | at least 3 worked problems (pole-star altitude, time-zone or solar-time conversion, parallax distance) |
| 12 | Cross-Links | the Read First notes |

- [ ] **celestial sphere**: at least 3 match(es) of `ทรงกลมฟ้า|celestial sphere`
- [ ] **celestial coordinates**: at least 2 match(es) of `ไรต์แอสเซนชัน|right ascension|เดคลิเนชัน|declination`
- [ ] **horizon coordinates**: at least 2 match(es) of `มุมเงย|altitude|มุมทิศ|azimuth`
- [ ] **meridian**: at least 1 match(es) of `เมริเดียน|meridian`
- [ ] **apparent solar time**: at least 1 match(es) of `เวลาสุริยคติปรากฏ|apparent solar time`
- [ ] **mean solar time**: at least 1 match(es) of `เวลาสุริยคติปานกลาง|mean solar time`
- [ ] **time zones**: at least 1 match(es) of `เขตเวลา|time zone`
- [ ] **parallax distance**: at least 2 match(es) of `แพรัลแลกซ์|parallax`
- [ ] **parsec**: at least 1 match(es) of `พาร์เซก|parsec`
- [ ] **elongation of planets**: at least 1 match(es) of `มุมห่าง|elongation`
- [ ] **star map / planisphere**: at least 1 match(es) of `แผนที่ดาว|star map|planisphere`
- [ ] **observing activity**: at least 1 match(es) of `สังเกตท้องฟ้า|stargazing|observ`

## 5 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP05` → PASS
- [ ] Global gates G1–G8 met; numbers for Thailand (latitudes, UTC+7, 105° E) are correct

## 6 | Hand-offs Expected (for SCI-WP13)

- `04_Earth Science - Overview` and `Science - Overview` (Earth group 3): add this note

---

## 7 | Completion Report

- **Owner:** edu-agent/WP05
- **Date:** 2026-11-25
- **Files created:** `Science/Advance/Earth Science/11_Celestial_Sphere_and_Timekeeping.md` (13,989 bytes)
- **Files edited:** `Science/improvement plan/SCI-WP05_Celestial_Sphere_and_Timekeeping.md` (status, owner, this report)
- **Checker:** `--wp SCI-WP05` → PASS (15 pass, 0 warn, 0 fail)
- **Mermaid parsed:** yes, one `flowchart LR` block parsed with mermaid 11 and jsdom: OK (`flowchart-v2`)
- **Hand-offs:** `04_Earth Science - Overview` and `Science - Overview` (Earth group 3) still need `[[11_Celestial_Sphere_and_Timekeeping]]`; collected by SCI-WP13
- **Open questions:** none

## 8 | Audit Notes

**Audited 2026-11-25.** Checker PASS, 0 fail; gates G1-G8 verified. See [[knowledge_audit_20261125_science-standards-reaudit]] for the closure table and per-package verdict.
