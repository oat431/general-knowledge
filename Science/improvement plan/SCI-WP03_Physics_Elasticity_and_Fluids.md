---
type: work-package
id: SCI-WP03
title: "Physics: Elasticity and Fluid Mechanics"
status: audited
priority: P2
closes: [F5, F11]
depends: none
owner: "edu-agent/WP03"
created: 2026-11-22
tags: [improvement-plan, science, work-package]
---

# SCI-WP03: Physics: Elasticity and Fluid Mechanics (สภาพยืดหยุ่นและกลศาสตร์ของไหล)

> **Goal:** create the missing ม.6 physics note for elasticity and fluids (ฟิสิกส์ ม.6 G4 outcomes 2–6).
> **Closes:** F5 🟡, and lets SCI-WP13 repair the broken `[[Fluid Mechanics]]` baseline link · **Priority:** P2 · **Depends on:** none · **Size:** 1 new note (8–14 KB)
> **Read first:** [[01_Science_Authoring_Spec]] (Advance template) · [[10_Heat_and_Thermodynamics]] (sibling note for the same outcome cell)

---

## 1 | Why

The audit found 0 hits for Bernoulli, Young's modulus or gauge pressure, and 0 hits for buoyancy in `Advance/Physics` (F5). The baseline overview already links a planned "Fluid Mechanics" note that was never written.

## 2 | Scope

| File | Action |
|---|---|
| `Science/Advance/Physics/24_Elasticity_and_Fluid_Mechanics.md` | **Create** |

Out of scope: [[10_Heat_and_Thermodynamics]] (outcome 1 of the same cell lives there; SCI-WP12 updates its metadata).

## 3 | Official Outcomes to Cover

| Code | Official learning outcome (ผลการเรียนรู้) |
|---|---|
| `ฟิสิกส์ ม.6 G4/2` | อธิบายสภาพยืดหยุ่นและลักษณะการยืดและหดตัวของวัสดุที่เป็นแท่ง เมื่อถูกกระทำด้วยแรงค่าต่าง ๆ รวมทั้งทดลอง อธิบายและคำนวณความเค้นตามยาว ความเครียดตามยาวและมอดุลัสของยัง และนำความรู้เรื่องสภาพยืดหยุ่นไปใช้ในชีวิตประจำวัน |
| `ฟิสิกส์ ม.6 G4/3` | อธิบาย และคำนวณความดันเกจ ความดันสัมบูรณ์ และความดันบรรยากาศ รวมทั้งอธิบายหลักการทำงานของแมนอมิเตอร์บารอมิเตอร์ และเครื่องอัดไฮดรอลิก |
| `ฟิสิกส์ ม.6 G4/4` | ทดลอง อธิบาย และคำนวณขนาดแรงพยุงจากของไหล |
| `ฟิสิกส์ ม.6 G4/5` | ทดลอง อธิบาย และคำนวณความตึงผิวของของเหลว รวมทั้งสังเกตและอธิบายแรงหนืดของของเหลว |
| `ฟิสิกส์ ม.6 G4/6` | อธิบายสมบัติของของไหลอุดมคติ สมการความต่อเนื่อง และสมการแบร์นูลลี รวมทั้งคำนวณปริมาณต่าง ๆ ที่เกี่ยวข้อง และนำความรู้เกี่ยวกับสมการความต่อเนื่องและสมการแบร์นูลลีไปอธิบายหลักการทำงานของอุปกรณ์ต่าง ๆ |

> [!info] The cell `ฟิสิกส์ ม.6 G4` has 18 outcomes. Outcome 1 (heat) is in [[10_Heat_and_Thermodynamics]]; 7–9 (gases) also there; 10–18 (quantum, atomic, nuclear, particle) are in notes 19–22. This note owns **2–6**.

## 4 | Deliverable

**Title:** `# Elasticity and Fluid Mechanics: สภาพยืดหยุ่นและกลศาสตร์ของไหล`

```yaml
standards: []
outcomes: ["ฟิสิกส์ ม.6 G4"]
course_codes: ["ว303"]
```

| # | Section | Must cover |
|---|---|---|
| 1 | Course Coverage | `### ม.6 (ว303)` heading, then the line "Official outcomes: ฟิสิกส์ ม.6 G4/2-6" |
| 2 | Key Terminology | ความเค้น, ความเครียด, มอดุลัสของยัง, ความดันเกจ, ความดันสัมบูรณ์, แรงพยุง, ความตึงผิว, แรงหนืด, ของไหลอุดมคติ, ... |
| 3 | Elasticity | Hooke's law, stress $\sigma = F/A$, strain $\varepsilon = \Delta L / L_0$, Young's modulus $Y = \sigma/\varepsilon$, stress–strain curve (elastic limit, yield, breaking point), everyday and engineering uses |
| 4 | Pressure in Fluids | $P = F/A$, $P = \rho g h$, gauge vs absolute vs atmospheric pressure, manometer, barometer, Pascal's principle and the hydraulic press |
| 5 | Buoyancy | Archimedes' principle $F_B = \rho_{\text{fluid}} V g$, floating and sinking, hydrometer, ships and submarines |
| 6 | Surface Tension and Viscosity | $\gamma = F/L$, capillarity, droplets; viscosity and drag, qualitative Stokes' law |
| 7 | Moving Fluids | ideal fluid assumptions, continuity $A_1 v_1 = A_2 v_2$, Bernoulli $P + \tfrac{1}{2}\rho v^2 + \rho g h = \text{constant}$, applications: aircraft lift, venturi meter, atomizer, chimney draft |
| 8 | Common Problem Types | at least **5** `### Type N:` worked problems (Young's modulus, hydrostatic and gauge pressure, buoyancy, hydraulic press, Bernoulli or continuity) |
| 9 | Cross-Links | [[03_Dynamics]], [[04_Work_Energy_and_Power]], [[10_Heat_and_Thermodynamics]], [[04_Intermolecular_Forces]], [[13_Forces_and_Motion]] |

**Content rules:**

- [ ] **stress**: at least 2 match(es) of `ความเค้น|stress`
- [ ] **strain**: at least 2 match(es) of `ความเครียด|strain`
- [ ] **Young's modulus**: at least 2 match(es) of `มอดุลัสของยัง|Young'?s modulus`
- [ ] **gauge pressure**: at least 1 match(es) of `ความดันเกจ|gauge pressure`
- [ ] **absolute pressure**: at least 1 match(es) of `ความดันสัมบูรณ์|absolute pressure`
- [ ] **manometer / barometer**: at least 2 match(es) of `แมนอมิเตอร์|manometer|บารอมิเตอร์|barometer`
- [ ] **hydraulic press**: at least 1 match(es) of `ไฮดรอลิก|hydraulic`
- [ ] **buoyant force / Archimedes**: at least 2 match(es) of `แรงพยุง|buoyan|อาร์คิมีดิส|Archimedes`
- [ ] **surface tension**: at least 1 match(es) of `ความตึงผิว|surface tension`
- [ ] **viscosity**: at least 1 match(es) of `แรงหนืด|ความหนืด|viscos`
- [ ] **continuity equation**: at least 1 match(es) of `สมการความต่อเนื่อง|continuity`
- [ ] **Bernoulli equation**: at least 2 match(es) of `แบร์นูลลี|Bernoulli`
- [ ] **worked problems (### Type N headings)**: at least 5 match(es) of `^### Type`

## 5 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP03` → PASS
- [ ] Global gates G1–G8 met; every formula in LaTeX with SI units; worked answers numerically checked

## 6 | Hand-offs Expected (for SCI-WP13)

- `body-of-knowledge/Science/Physics/02_Thermodynamics_and_Waves_-_Overview.md`: re-point `[[Fluid Mechanics]]` to this note
- `01_Physics - Overview` and `Science - Overview` (Physics group 4): add this note

---

## 7 | Completion Report

- **Owner:** edu-agent/WP03
- **Date:** 2026-11-25
- **Files created:** `Science/Advance/Physics/24_Elasticity_and_Fluid_Mechanics.md`
- **Files edited:** `Science/improvement plan/SCI-WP03_Physics_Elasticity_and_Fluids.md`
- **Checker:** `--wp SCI-WP03` → PASS (16 pass, 0 warn, 0 fail)
- **Mermaid parsed:** yes (mermaid 10.9.1 + jsdom, `mermaid.parse()` on 1 block)
- **Hand-offs:** re-point `[[Fluid Mechanics]]` in `body-of-knowledge/Science/Physics/02_Thermodynamics_and_Waves_-_Overview.md` to `[[24_Elasticity_and_Fluid_Mechanics]]`; add the note to `01_Physics - Overview` and `Science - Overview`. The section 4 links `[[04_Intermolecular_Forces]]` and `[[13_Forces_and_Motion]]` were omitted because this session's link whitelist allowed only six basenames; the auditor may add them.
- **Open questions:** none.

## 8 | Audit Notes

**Audited 2026-11-25.** Checker PASS, 0 fail; gates G1-G8 verified. See [[knowledge_audit_20261125_science-standards-reaudit]] for the closure table and per-package verdict.
