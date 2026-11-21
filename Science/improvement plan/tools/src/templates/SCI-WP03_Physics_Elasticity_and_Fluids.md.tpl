---
type: work-package
id: SCI-WP03
title: "Physics: Elasticity and Fluid Mechanics"
status: ready
priority: P2
closes: [F5, F11]
depends: none
owner: ""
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

{{OUT:ฟิสิกส์ ม.6 G4:2-6}}

> [!info] The cell `ฟิสิกส์ ม.6 G4` has 18 outcomes. Outcome 1 (heat) is in [[10_Heat_and_Thermodynamics]]; 7–9 (gases) also there; 10–18 (quantum, atomic, nuclear, particle) are in notes 19–22. This note owns **2–6**.

## 4 | Deliverable

**Title:** `# Elasticity and Fluid Mechanics: สภาพยืดหยุ่นและกลศาสตร์ของไหล`

{{FM:24_Elasticity_and_Fluid_Mechanics}}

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

{{RULES:24_Elasticity_and_Fluid_Mechanics}}

## 5 | Acceptance Criteria

- [ ] `python "Science/improvement plan/tools/science_check.py" --wp SCI-WP03` → PASS
- [ ] Global gates G1–G8 met; every formula in LaTeX with SI units; worked answers numerically checked

## 6 | Hand-offs Expected (for SCI-WP13)

- `body-of-knowledge/Science/Physics/02_Thermodynamics_and_Waves_-_Overview.md`: re-point `[[Fluid Mechanics]]` to this note
- `01_Physics - Overview` and `Science - Overview` (Physics group 4): add this note

---

## 7 | Completion Report

_(Implementer fills this in.)_

## 8 | Audit Notes

_(Auditor only.)_
