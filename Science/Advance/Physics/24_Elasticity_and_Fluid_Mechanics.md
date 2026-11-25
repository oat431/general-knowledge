---
tags:
  - physics
  - advance
  - elasticity
  - fluid-mechanics
  - ipst
source: "IPST (สสวท.) Physics Curriculum B.E. 2551 (2008, revised 2560/2017)"
created: 2026-11-25
course_codes: ["ว303"]
standards: []
outcomes: ["ฟิสิกส์ ม.6 G4"]
---

# Elasticity and Fluid Mechanics: สภาพยืดหยุ่นและกลศาสตร์ของไหล

> *"The sea, once it casts its spell, holds one in its net of wonder forever."* (Jacques Cousteau)

Elasticity explains how a solid changes shape under a force and springs back when the force is removed. Fluid mechanics explains how liquids and gases push on their containers, why a steel ship floats, and why water speeds up when a pipe narrows. Both turn the force and energy ideas of ม.4 into engineering language.

For Thai ม.6 students in ว303 it is the bridge from mechanics to engineering: stress in a cable, pressure under a diving mask, buoyancy on a boat in the Chao Phraya and lift on a wing are one force balance.

---

## 1 | Course Coverage

### ม.6 (ว303)

| Semester | Scope | Key Skills |
|---|---|---|
| **Semester 1** | Elasticity, Hooke's law, stress, strain, Young's modulus, the stress-strain curve; pressure, gauge and absolute pressure, manometer, barometer, Pascal's principle, the hydraulic press | Calculate stress, strain and Young's modulus; convert gauge and absolute pressure; solve hydraulic press problems |
| **Semester 2** | Buoyancy, surface tension, viscosity, ideal fluids, continuity and Bernoulli equations, applications | Solve floating and submerged bodies; apply continuity and Bernoulli to pipes, Venturi meters, atomizers and wings |

Official outcomes: ฟิสิกส์ ม.6 G4/2-6

---

## 2 | Key Terminology

| Thai | English | Symbol/Notes |
|---|---|---|
| ความเค้น | Stress | $\sigma = F/A$ (Pa) |
| ความเครียด | Strain | $\varepsilon = \Delta L/L_0$, no unit |
| มอดุลัสของยัง | Young's modulus | $Y = \sigma/\varepsilon$ (Pa) |
| ขีดจำกัดยืดหยุ่น | Elastic limit | Beyond it, deformation is permanent |
| ความดันเกจ | Gauge pressure | $P - P_{\text{atm}}$ |
| ความดันสัมบูรณ์ | Absolute pressure | $P_{\text{atm}} + \rho g h$ |
| ความดันบรรยากาศ | Atmospheric pressure | $1.013 \times 10^5$ Pa |
| แมนอมิเตอร์ | Manometer | U-tube |
| บารอมิเตอร์ | Barometer | Mercury column, 760 mm |
| เครื่องอัดไฮดรอลิก | Hydraulic press | $F_1/A_1 = F_2/A_2$ |
| แรงพยุง | Buoyant force | $F_B = \rho_{\text{fluid}} V g$ |
| ความตึงผิว | Surface tension | $\gamma = F/L$ (N/m) |
| แรงหนืด | Viscous force | Friction between layers |
| ความหนืด | Viscosity | $\eta$ (Pa·s) |
| ของไหลอุดมคติ | Ideal fluid | Incompressible, non-viscous |
| สมการความต่อเนื่อง | Continuity equation | $A_1 v_1 = A_2 v_2$ |
| สมการแบร์นูลลี | Bernoulli equation | $P + \frac{1}{2}\rho v^2 + \rho g h = \text{constant}$ |

---

## 3 | Key Concepts

### 3.1 Elasticity, Stress and Strain

Elasticity (สภาพยืดหยุ่น) is a solid's ability to return to its original shape after the deforming force is removed. For small deformations the extension is proportional to the force (Hooke's law), $F = k\Delta L$; for a rod or wire the same law uses size-independent quantities:

$$\sigma = \frac{F}{A}, \qquad \varepsilon = \frac{\Delta L}{L_0}, \qquad Y = \frac{\sigma}{\varepsilon} = \frac{F L_0}{A \Delta L}$$

Stress (ความเค้น) is force per unit area in pascal (Pa); strain (ความเครียด) is the fractional change in length and has no unit; Young's modulus (มอดุลัสของยัง) is their ratio, so a stiffer material has a larger $Y$. Steel has $Y \approx 2.0 \times 10^{11}$ Pa, bone $1.8 \times 10^{10}$ Pa and rubber only $1.0 \times 10^{7}$ Pa.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#19362D','primaryTextColor':'#CDD3D1','primaryBorderColor':'#1FB854','lineColor':'#1FB854','background':'#1B1717','mainBkg':'#19362D','clusterBkg':'#161212','edgeLabelBackground':'#161212','titleColor':'#1FB854','fontSize':'14px'}}}%%
flowchart LR
    A["Stress applied"] --> B["Proportional region<br/>stress proportional to strain"]
    B --> C["Elastic limit<br/>still returns to shape"]
    C --> D["Yield point<br/>permanent deformation starts"]
    D --> E["Plastic region<br/>large strain, small extra stress"]
    E --> F["Breaking point<br/>fracture"]
```

Below the elastic limit the wire returns to its original length; past the yield point it stays longer, and at the breaking point it fractures. Steel stretches a long way before breaking, which is why steel bars take the tension in reinforced concrete and steel cables carry bridges; cables keep the working stress below about one third of the yield strength, the safety factor.

### 3.2 Pressure in Fluids

Pressure (ความดัน) is normal force per unit area, $P = F/A$, in pascal. In a fluid at rest the pressure grows with depth because the fluid below supports the weight above:

$$P = P_0 + \rho g h$$

With the surface open to air, $P_0 = P_{\text{atm}} = 1.013 \times 10^5$ Pa, which is 760 mmHg or 1 atm. Gauges quote the difference from the atmosphere:

$$P_{\text{abs}} = P_{\text{atm}} + P_{\text{gauge}}, \qquad P_{\text{gauge}} = \rho g h$$

Gauge pressure (ความดันเกจ) is the reading above the surrounding air, such as 220 kPa on a tyre gauge; absolute pressure (ความดันสัมบูรณ์) is measured from vacuum.

A manometer (แมนอมิเตอร์) is a U-tube joined to a gas supply, so $P_{\text{gas}} = P_{\text{atm}} + \rho g h$. A barometer (บารอมิเตอร์) is a sealed mercury tube in a bath: the column stops at $h = P_{\text{atm}}/(\rho g) = 0.76$ m and reads atmospheric pressure directly.

Pascal's principle (หลักของปาสกาล) states that a pressure change applied to an enclosed fluid is transmitted undiminished throughout it. In a hydraulic press (เครื่องอัดไฮดรอลิก) this gives

$$\frac{F_1}{A_1} = \frac{F_2}{A_2}, \qquad F_1 d_1 = F_2 d_2$$

A small force on a small piston lifts a large load, at the cost of a longer stroke; car brakes, the lift in a repair shop (แม่แรงยกรถ) and the arm of an excavator (รถขุด) use the same idea.

### 3.3 Buoyancy

The pressure at the bottom of a submerged body is larger than at the top, so the net upward force on a cylinder of height $h$ and area $A$ is

$$F_B = (P_{\text{bottom}} - P_{\text{top}})A = \rho g h A = \rho V g$$

Archimedes' principle (กฎของอาร์คิมีดิส) generalises this: the buoyant force (แรงพยุง) equals the weight of the displaced fluid,

$$F_B = \rho_{\text{fluid}} V_{\text{disp}} g$$

A floating body displaces just enough fluid to balance its weight, so $F_B = mg$ and $V_{\text{sub}}/V = \rho_{\text{body}}/\rho_{\text{fluid}}$; it floats when its density is lower than the fluid's, stays neutrally buoyant when they are equal, and sinks when it is denser.

A steel ship floats because its hollow hull displaces a large volume, so the average density of hull plus air is below that of water. A submarine (เรือดำน้ำ) fills and empties ballast tanks (ถังอับเฉา) to change that density; a hydrometer (ไฮโดรมิเตอร์) floats at a depth set by the liquid's density, and ice floats with about 92 percent of its volume submerged.

### 3.4 Surface Tension and Viscosity

Surface tension (ความตึงผิว) is the force per unit length along a liquid surface, $\gamma = F/L$ in N/m, and also the energy needed to create one square metre of new surface. It pulls droplets and soap bubbles into spheres, lets a water strider (จิงโจ้น้ำ) stand on a pond, and drives capillary rise (การขึ้นของของเหลวในหลอดแคบ):

$$h = \frac{2\gamma \cos\theta}{\rho g r}$$

Detergent lowers $\gamma$, which is why soapy water wets cloth better than plain water.

Viscosity (ความหนืด) is internal resistance to flow: neighbouring layers slide at different speeds, and friction between them produces a viscous force (แรงหนืด). For a fluid sheared between two plates,

$$F = \eta A \frac{\Delta v}{\Delta y}$$

where $\eta$ is the viscosity in Pa·s. Water at 20 °C is about $1.0 \times 10^{-3}$ Pa·s and honey several Pa·s. Heating a liquid lowers its viscosity, while heating a gas raises it. Stokes' law for a small sphere is $F_d = 6\pi\eta r v$, so fine dust settles slowly, and the Reynolds number $Re = \rho v D/\eta$ marks the change from laminar to turbulent flow.

### 3.5 Ideal Fluids, Continuity and Bernoulli

An ideal fluid (ของไหลอุดมคติ) is incompressible, non-viscous, in steady flow and irrotational. For such a fluid, mass conservation in a pipe gives the continuity equation (สมการความต่อเนื่อง):

$$A_1 v_1 = A_2 v_2 = Q$$

A narrow section must flow faster, which is why a river speeds up in a gorge and a hose nozzle accelerates water. Energy conservation then gives the Bernoulli equation (สมการแบร์นูลลี):

$$P_1 + \frac{1}{2}\rho v_1^2 + \rho g h_1 = P_2 + \frac{1}{2}\rho v_2^2 + \rho g h_2 = \text{constant}$$

The terms are pressure, kinetic and gravitational energy per unit volume: high speed means low pressure, and greater height means lower pressure. For a tank with a small hole, $P_1 = P_2 = P_{\text{atm}}$ gives Torricelli's $v = \sqrt{2gh}$.

| Device | Principle | Effect |
|---|---|---|
| Venturi meter (มาตรวัดเวนจูรี) | Continuity and Bernoulli | The narrow throat speeds the flow and drops the pressure, so $\Delta P$ measures $Q$ |
| Atomizer (เครื่องพ่นละออง) | Bernoulli | Fast air lowers the pressure over a tube and draws liquid up into droplets |
| Aircraft wing (ปีกเครื่องบิน) | Bernoulli and Newton | Faster air over the curved top lowers the pressure, producing lift (แรงยก) |
| Chimney (ปล่องไฟ) | Bernoulli and stack effect | Wind over the top lowers the pressure and draws smoke upward |

The model is approximate, since viscosity reduces the pressure recovery after a Venturi, but Bernoulli remains the first tool for estimating flow in pipes, sprays and ducts.

---

## 4 | Common Problem Types

### Type 1: Young's Modulus of a Wire
> A steel wire 2.0 m long with cross-sectional area $1.0 \text{ mm}^2$ stretches by 1.0 mm under a 100 N load. Find the stress, the strain and Young's modulus.

**Solution:** With $A = 1.0 \times 10^{-6} \text{ m}^2$,

$$\sigma = \frac{F}{A} = \frac{100}{1.0 \times 10^{-6}} = 1.0 \times 10^8 \text{ Pa}, \quad \varepsilon = \frac{1.0 \times 10^{-3}}{2.0} = 5.0 \times 10^{-4}$$

$$Y = \frac{\sigma}{\varepsilon} = \frac{1.0 \times 10^8}{5.0 \times 10^{-4}} = 2.0 \times 10^{11} \text{ Pa}$$

### Type 2: Gauge and Absolute Pressure
> A diver is 10 m below the surface of a lake. Find the gauge and absolute pressure. Take $\rho = 1000 \text{ kg/m}^3$ and $P_{\text{atm}} = 1.013 \times 10^5 \text{ Pa}$.

**Solution:**

$$P_{\text{gauge}} = \rho g h = 1000 \times 9.8 \times 10 = 9.8 \times 10^4 \text{ Pa}$$

$$P_{\text{abs}} = P_{\text{atm}} + P_{\text{gauge}} = 1.013 \times 10^5 + 9.8 \times 10^4 = 1.99 \times 10^5 \text{ Pa}$$

### Type 3: Hydraulic Press
> A hydraulic press has an input piston of radius 2.0 cm and an output piston of radius 20 cm. A 200 N force is applied to the input. Find the output force and the output distance when the input moves 10 cm.

**Solution:** The areas are $A_1 = 1.26 \times 10^{-3} \text{ m}^2$ and $A_2 = 0.126 \text{ m}^2$, a ratio of 100.

$$F_2 = F_1 \frac{A_2}{A_1} = 200 \times 100 = 2.0 \times 10^4 \text{ N}, \quad d_2 = 0.10 \times \frac{1}{100} = 1.0 \text{ mm}$$

The force is multiplied by 100 while the distance is divided by 100, so the work is the same.

### Type 4: Floating Ice
> A block of ice of volume 0.50 m³ floats in fresh water. Take $\rho_{\text{ice}} = 917 \text{ kg/m}^3$ and $\rho_{\text{water}} = 1000 \text{ kg/m}^3$. Find the buoyant force and the submerged volume.

**Solution:** For a floating body the buoyant force equals the weight:

$$F_B = \rho_{\text{ice}} V g = 917 \times 0.50 \times 9.8 = 4.49 \times 10^3 \text{ N}$$

$$V_{\text{sub}} = \frac{F_B}{\rho_{\text{water}} g} = \frac{4.49 \times 10^3}{1000 \times 9.8} = 0.458 \text{ m}^3$$

### Type 5: Continuity and Bernoulli in a Venturi Meter
> Water flows at 2.0 m/s in a pipe of diameter 10 cm that narrows to a throat of diameter 5.0 cm. Find the throat speed and the pressure drop.

**Solution:** The area ratio is $(10/5)^2 = 4$, so continuity gives $v_2 = 4v_1 = 8.0 \text{ m/s}$. With no height change,

$$\Delta P = \frac{1}{2}\rho (v_2^2 - v_1^2) = \frac{1}{2}(1000)(64 - 4) = 3.0 \times 10^4 \text{ Pa}$$

A manometer across the two points reads this 30 kPa difference.

---

## 5 | Cross-Links

- [[03_Dynamics]]: stress, pressure and buoyancy are force balances built from Newton's laws
- [[04_Work_Energy_and_Power]]: Bernoulli is the work-energy theorem applied to a volume of fluid
- [[10_Heat_and_Thermodynamics]]: same outcome cell; pressure, ideal gases and thermal expansion
- [[07_Oscillations]]: Hooke's law $F = -kx$ is the restoring force behind simple harmonic motion
- [[01_Measurement_and_Scientific_Method]]: uncertainty in length, force and pressure measurements
- [[13_Forces_and_Motion]]: the school-level pressure, buoyancy and friction this note formalises
- [[04_Intermolecular_Forces]]: surface tension and viscosity are macroscopic effects of molecular attraction
