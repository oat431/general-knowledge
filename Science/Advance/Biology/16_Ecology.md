---
tags:
  - biology
  - advance
  - ecology
  - ipst
source: "IPST (สสวท.) Biology Curriculum B.E. 2551 (2008, revised 2560/2017)"
created: 2026-07-30
updated: 2026-11-25
course_codes: ["ว323"]
standards: ["ว1.1 ม.4/1-3"]
outcomes: ["ชีววิทยา ม.6 G5"]
---

# Ecology: นิเวศวิทยา

> *"In nature, nothing exists alone."* (Rachel Carson)

Ecology (นิเวศวิทยา) is the scientific study of the interactions between organisms and their environment. It operates at multiple levels: individual organisms, populations (ประชากร), communities (ชุมชน), ecosystems (ระบบนิเวศ), and the biosphere (ชีวมณฑล). Energy flows through ecosystems while matter cycles within them, creating the fundamental patterns that sustain life on Earth.

At the ecosystem level, energy enters primarily through photosynthesis by producers (ผู้ผลิต) and flows through trophic levels (ระดับ trophic) via consumption. Matter, unlike energy, is recycled through biogeochemical cycles (วัฏจักรสารเคมีในระบบนิเวศ) including the water, carbon, nitrogen, and phosphorus cycles. Population dynamics are governed by birth rates, death rates, immigration, and emigration, producing characteristic growth curves.

---

## 1 | Course Coverage

### ม.6 (ว323)

| Semester | Scope | Key Skills |
|---|---|---|
| **Semester 1** | Ecosystem components, energy flow, food chains/webs, ecological pyramids, biogeochemical cycles | Constructing food webs, calculating ecological pyramids, tracing nutrient cycles |
| **Semester 2** | Population ecology (growth curves, carrying capacity), community ecology (symbiosis, succession) | Analyzing population growth models, identifying species interactions, describing ecological succession |

---

## 2 | Key Terminology

| Thai | English | Symbol/Notes |
|---|---|---|
| นิเวศวิทยา | Ecology | Study of organism-environment interactions |
| ระบบนิเวศ | Ecosystem | Community + abiotic environment |
| ประชากร | Population | Group of same species in an area |
| ชุมชน | Community (biotic) | All populations in an area |
| ห่วงโซ่อาหาร | Food chain | Linear feeding relationship |
| ใยอาหาร | Food web | Interconnected food chains |
| ระดับ trophic | Trophic level | Position in food chain |
| ผู้ผลิต / พืชสีเขียว | Producer | Autotroph: photosynthesis |
| ผู้บริโภค | Consumer | Heterotroph |
| ผู้ย่อยสลาย | Decomposer | Break down dead matter |
| พลังงานศักย์สุทธิ / NPP | Net primary productivity | Energy available after respiration |
| วัฏจักรน้ำ | Water cycle | Evaporation, condensation, precipitation |
| วัฏจักรคาร์บอน | Carbon cycle | CO₂ fixation, respiration, combustion |
| วัฏจักรไนโตรเจน | Nitrogen cycle | N₂ fixation, nitrification, denitrification |
| ความจุรับได้ / K | Carrying capacity | Max population an environment can sustain |
| การเปลี่ยนแปลงของชุมชน | Ecological succession | Primary and secondary |

---

## 3 | Key Concepts

### 3.1 Ecosystem Components (ส่วนประกอบของระบบนิเวศ)

An ecosystem consists of **biotic components** (สิ่งมีชีวิต): producers, consumers (primary, secondary, tertiary), and decomposers, and **abiotic components** (สิ่งไม่มีชีวิต), sunlight, temperature, water, soil minerals, and pH. Producers (autotrophs) convert inorganic matter into organic matter through photosynthesis or chemosynthesis.

### 3.2 Energy Flow (การไหลของพลังงาน)

Energy enters ecosystems as sunlight, captured by producers through photosynthesis. **Net primary productivity** (NPP, พลังงานศักย์สุทธิ) = GPP − respiration. Energy transfers between trophic levels at roughly **10% efficiency** (Rule of Ten). This limits the number of trophic levels (typically 4–5).

**Ecological pyramids** (พีระมิดนิเวศ) represent:
- **Pyramid of numbers**: number of organisms at each level
- **Pyramid of biomass**: dry mass at each level
- **Pyramid of energy**: energy flow (always upright)

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#19362D','primaryTextColor':'#CDD3D1','primaryBorderColor':'#1FB854','lineColor':'#1FB854','background':'#1B1717','mainBkg':'#19362D','clusterBkg':'#161212','edgeLabelBackground':'#161212','titleColor':'#1FB854','fontSize':'14px'}}}%%
flowchart TD
    SUN["Sun"] --> PROD["Producers and Plants"]
    PROD --> PC["Primary Consumers"]
    PC --> SC["Secondary Consumers"]
    SC --> TC["Tertiary Consumers"]
    PROD --> DEC1["Decomposers"]
    PC --> DEC1
    SC --> DEC1
    DEC1 --> NUT["Nutrients to Soil"]
    NUT --> PROD
```

### 3.3 Food Chains and Food Webs

A **food chain** is a linear sequence of organisms through which energy flows (e.g., grass → rabbit → fox → eagle). A **food web** is a network of interconnected food chains showing the complexity of feeding relationships. Most organisms occupy multiple trophic levels.

### 3.4 Biogeochemical Cycles (วัฏจักรสารเคมีในระบบนิเวศ)

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#19362D','primaryTextColor':'#CDD3D1','primaryBorderColor':'#1FB854','lineColor':'#1FB854','background':'#1B1717','mainBkg':'#19362D','clusterBkg':'#161212','edgeLabelBackground':'#161212','titleColor':'#1FB854','fontSize':'14px'}}}%%
flowchart TD
    CYCLES["Biogeochemical Cycles"] --> WAT["Water Cycle"]
    CYCLES --> CARB["Carbon Cycle"]
    CYCLES --> NIT["Nitrogen Cycle"]
    CYCLES --> PHOS["Phosphorus Cycle"]
    WAT --> W1["Evaporation to Precipitation"]
    CARB --> C1["Photosynthesis and Respiration"]
    NIT --> N1["Fixation to Denitrification"]
    PHOS --> P1["Weathering to Sedimentation"]
```

- **Water cycle**: evaporation → condensation → precipitation → runoff/infiltration
- **Carbon cycle**: CO₂ fixation by photosynthesis, release by respiration, combustion, and decomposition; fossil fuels as carbon reservoirs
- **Nitrogen cycle**: N₂ fixation (by Rhizobium and lightning) → nitrification (NH₃ → NO₂⁻ → NO₃⁻) → assimilation → ammonification → denitrification (NO₃⁻ → N₂)
- **Phosphorus cycle**: weathering of rocks → absorption by plants → transfer through food chain → decomposition → sedimentation (no atmospheric phase)

### 3.5 Population Ecology (นิเวศวิทยาประชากร)

Population growth models include:
- **Exponential growth** (J-curve): $N_t = N_0 e^{rt}$, unlimited resources
- **Logistic growth** (S-curve): $rac{dN}{dt} = rN\left(rac{K - N}{K}
ight)$: limited by carrying capacity (K)

Factors limiting population: **density-dependent** (competition, predation, disease) and **density-independent** (weather, natural disasters).

### 3.6 Community Ecology (นิเวศวิทยาชุมชน)

Species interactions include:
- **Symbiosis** (อยู่ร่วม): mutualism (+/+), commensalism (+/0), parasitism (+/−)
- **Competition** (−/−): interspecific and intraspecific
- **Predation** (+/−): predator-prey relationships with co-evolution

**Ecological succession** (การเปลี่ยนแปลงของชุมชน): primary (on bare substrate) and secondary (after disturbance). Climax community (ชุมชนไคลแมกซ์) is the stable endpoint.

---

## 4 | Common Problem Types

### Type 1: Energy Flow Calculation
> A grassland ecosystem has NPP of 20,000 kJ/m²/year. Calculate the energy available to secondary consumers.

**Solution:**
1. Producers (NPP) = 20,000 kJ/m²/year
2. Primary consumers receive ~10% = 2,000 kJ/m²/year
3. Secondary consumers receive ~10% of primary = 200 kJ/m²/year
4. Energy available to secondary consumers ≈ 200 kJ/m²/year

### Type 2: Population Growth
> A bacterial population starts with 100 individuals, grows at r = 0.5/hour. What is the population after 6 hours (assuming unlimited resources)?

**Solution:**
1. Use exponential growth: $N_t = N_0 e^{rt}$
2. $N_t = 100 \times e^{0.5 \times 6} = 100 \times e^3$
3. $N_t = 100 \times 20.09 ≈ 2{,}009$ bacteria

---

## 5 | Cross-Links

- [[17_Environmental_Science]]: conservation and biodiversity
- [[15_Human_Reproduction_and_Development]]: population growth and reproductive strategies
- [[../../Advance/Chemistry/18_Biochemistry|Chemistry: Biochemistry]]: biogeochemical cycles involve chemical transformations
- [[20_Bioethics]]: ethical considerations in conservation
