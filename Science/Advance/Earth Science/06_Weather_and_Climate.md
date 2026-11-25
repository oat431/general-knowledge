---
tags:
  - earth-science
  - advance
  - atmosphere
  - weather
  - climate
  - ipst
source: "IPST (สสวท.) Earth Science Curriculum B.E. 2551 (2008, revised 2560/2017)"
created: 2026-07-30
updated: 2026-11-25
course_codes: ["ว342"]
standards: ["ว3.2 ม.6/7-10", "ว3.2 ม.6/14"]
outcomes: ["โลก ม.5 G2"]
---

# Weather and Climate: อากาศและภูมิอากาศ

> *"The atmosphere is to the Earth what the peel is to an apple: thin, protective, and essential."* (Anonymous meteorologist)

Weather (อากาศ) refers to the short-term state of the atmosphere at a particular place and time, including temperature, pressure, wind, and humidity. Climate (ภูมิอากาศ) is the long-term average of weather patterns over 30 years or more. Understanding the distinction between these two concepts is fundamental to Earth Science, as it governs everything from daily forecasts to global climate models (แบบจำลองภูมิอากาศ).

The atmosphere (บรรยากาศ) is a layered envelope of gases surrounding Earth, held by gravity. Each layer has distinct temperature profiles and functions: from the troposphere (โทรโพสเฟียร์), where all weather occurs, to the stratosphere (สตราโทสเฟียร์), which contains the protective ozone layer (ชั้นโอโซน). Atmospheric dynamics are driven by solar radiation (รังสีจากดวงอาทิตย์) and Earth's rotation, producing global wind systems and pressure belts.

---

## 1 | Course Coverage

### ม.5 (ว342)

| Semester | Scope | Key Skills |
|---|---|---|
| **Semester 1** | Atmospheric layers, atmospheric pressure, wind systems, humidity and cloud formation, weather-map symbols and station models | Reading weather maps (แผนที่อากาศ), decoding station models, interpreting pressure data, identifying cloud types |
| **Semester 2** | Weather fronts, pressure systems, climate classification, El Niño/La Niña oscillations | Analyzing climate data, understanding global circulation patterns, interpreting climate graphs |

---

## 2 | Key Terminology

| Thai | English | Symbol/Notes |
|---|---|---|
| บรรยากาศ | Atmosphere | Layer of gases around Earth |
| โทรโพสเฟียร์ | Troposphere | 0–12 km, weather layer |
| สตราโทสเฟียร์ | Stratosphere | 12–50 km, ozone layer |
| มีโซสเฟียร์ | Mesosphere | 50–85 km, meteor burn-up |
| เทอร์โมสเฟียร์ | Thermosphere | 85–600 km, auroras |
| ไอโอโนสเฟียร์ | Ionosphere | Ionized layer, radio reflection |
| ความกดอากาศ | Atmospheric pressure | $P = \rho g h$, measured in hPa |
| ลม | Wind | Horizontal air movement |
| ปรากฏการณ์คอริออลิส | Coriolis effect | Deflection by Earth's rotation |
| ความชื้น | Humidity | Water vapor content |
| เมฆ | Cloud | Condensed water droplets/ice |
| แนวปะทะอากาศ | Weather front | Boundary between air masses |
| ภูมิอากาศ | Climate | 30-year weather average |
| ปรากฏการณ์เอลนีโญ | El Niño | ENSO warm phase |
| แผนที่อากาศ | Weather map (synoptic chart) | Plots many stations at one moment |
| แบบจำลองสถานี | Station model | Fixed layout for a station's data |
| สัญลักษณ์ลมฟ้าอากาศ | Weather symbol | Cloud cover, wind barb, present weather |
| ไอโซบาร์ | Isobar | Line of equal sea-level pressure |

---

## 3 | Key Concepts

### 3.1 Atmospheric Layers (ชั้นบรรยากาศ)

Earth's atmosphere has five principal layers, defined by temperature gradients:

| Layer | Altitude (km) | Temperature Trend | Key Feature |
|---|---|---|---|
| **Troposphere** (โทรโพสเฟียร์) | 0–12 | Decreases ($-6.5\ ^\circ\text{C}/\text{km}$) | All weather; convection |
| **Stratosphere** (สตราโทสเฟียร์) | 12–50 | Increases | Ozone layer ($\ce{O3}$) absorbs UV |
| **Mesosphere** (มีโซสเฟียร์) | 50–85 | Decreases (coldest layer) | Meteor ablation |
| **Thermosphere** (เทอร์โมสเฟียร์) | 85–600 | Increases (to $2000\ ^\circ\text{C}$) | Auroras, ISS orbit |
| **Exosphere** (เอกโซสเฟียร์) | 600–10,000 | N/A | Satellites, gradual space transition |

The **ionosphere** (ไอโอโนสเฟียร์) overlaps the mesosphere and thermosphere, where solar radiation ionizes gas molecules, enabling long-range radio communication.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#19362D','primaryTextColor':'#CDD3D1','primaryBorderColor':'#1FB854','lineColor':'#1FB854','background':'#1B1717','mainBkg':'#19362D','clusterBkg':'#161212','edgeLabelBackground':'#161212','titleColor':'#1FB854','fontSize':'14px'}}}%%
flowchart TD
    ATM["Atmosphere<br/>บรรยากาศ"] --> TROPO["Troposphere โทรโพสเฟียร์<br/>0–12 km, weather, T decreases"]
    TROPO --> STRATO["Stratosphere สตราโทสเฟียร์<br/>12–50 km, ozone layer, T rises"]
    STRATO --> MESO["Mesosphere มีโซสเฟียร์<br/>50–85 km, meteors burn up"]
    MESO --> THERMO["Thermosphere เทอร์โมสเฟียร์<br/>85–600 km, auroras"]
    THERMO --> EXO["Exosphere เอกโซสเฟียร์<br/>600–10000 km, satellites"]
```


### 3.2 Atmospheric Pressure and Wind (ความกดอากาศและลม)

Atmospheric pressure is the weight of air per unit area, measured with a barometer (บารอมิเตอร์). Standard sea-level pressure is $1013.25$ hPa. Pressure decreases with altitude following the barometric formula:

$$P = P_0 \cdot e^{-\frac{Mgh}{RT}}$$

Wind (ลม) flows from high to low pressure but is deflected by the **Coriolis effect** (ปรากฏการณ์คอริออลิส):
- Deflected **right** in the Northern Hemisphere
- Deflected **left** in the Southern Hemisphere

**Global wind belts:**
- **Trade winds** (ลมสินค้า): $0$–$30^\circ$ N/S, blow east to west
- **Westerlies** (ลมตะวันตก): $30$–$60^\circ$ N/S, blow west to east
- **Polar easterlies** (ลมตะวันออกขั้วโลก): $60$–$90^\circ$ N/S

### 3.3 Humidity and Clouds (ความชื้นและเมฆ)

**Relative humidity** (ความชื้นสัมพัทธ์) is the ratio of actual water vapor to maximum capacity at a given temperature:

$$RH = \frac{\text{actual vapor pressure}}{\text{saturation vapor pressure}} \times 100\%$$

Clouds form when air reaches the **dew point** (จุดน้ำค้าง): the temperature at which condensation begins.

**Cloud types (ชนิดของเมฆ):**

| Prefix/Suffix | Meaning | Example |
|---|---|---|
| **Cirro-** (ซิรโร) | High altitude ($>6$ km) | Cirrus: wispy, ice crystals |
| **Cumulo-** (คิวมูโล) | Heaped, vertical | Cumulus: fair weather |
| **Strato-** (สตราโต) | Layered, flat | Stratus: overcast |
| **-nimbus** (นิมบัส) | Rain-bearing | Cumulonimbus: thunderstorms |

### 3.4 Weather Fronts (แนวปะทะอากาศ)

A **front** is the boundary between two air masses (มวลอากาศ) of different temperature and humidity:

- **Cold front** (แนวปะทะอากาศเย็น): Cold air pushes under warm air → steep slope, intense but brief storms
- **Warm front** (แนวปะทะอากาศอุ่น): Warm air rides over cold air → gentle slope, prolonged rain
- **Occluded front** (แนวปะทะอากาศคลุมเครือ): Cold front catches warm front
- **Stationary front** (แนวปะทะอากาศหยุดนิ่ง): Boundary does not move

**Pressure systems (ระบบความกดอากาศ):**
- **Low pressure** (ต่ำกด): cyclone (พายุหมุน): rising air, clouds, storms
- **High pressure** (สูงกด): anticyclone: sinking air, clear skies

### 3.5 Weather Maps and Station Models (แผนที่อากาศและแบบจำลองสถานี)

A **weather map** (แผนที่อากาศ), also called a synoptic chart, plots observations from many stations taken at the same moment, so that pressure systems, fronts, and air masses can be compared at a glance. The charts issued by the Thai Meteorological Department (กรมอุตุนิยมวิทยา) use the same international conventions as charts elsewhere.

**Station model (แบบจำลองสถานี).** Each station is drawn as a small circle with fixed positions for its data, so a trained reader decodes a whole observation in seconds:

| Position | Weather symbol (สัญลักษณ์ลมฟ้าอากาศ) | Meaning |
|---|---|---|
| Upper left | Number, e.g. 31 | Air temperature (°C) |
| Lower left | Number, e.g. 24 | Dew point (°C); a small gap from temperature means humid air |
| Upper right | Number, e.g. 1008 | Sea-level pressure (hPa) |
| Right side | $+2$, $-1$ | Pressure tendency over the last 3 hours (rising or falling) |
| Centre circle | Empty, half filled, filled | Cloud cover (0%, 50%, 100%) |
| Shaft with feathers | Barb pointing into the wind | Wind direction; each full feather is 10 knots |

**Chart symbols.** Isobars (ไอโซบาร์) join points of equal sea-level pressure: widely spaced isobars mean light wind, closely spaced isobars mean a steep pressure gradient and strong wind. **H** and **L** mark high and low pressure centres. A cold front is drawn with triangles and a warm front with semicircles, each on the side toward which the front is moving. Shading and hatched marks indicate rain, showers, or thunderstorms.

**Making a basic forecast (การพยากรณ์อากาศเบื้องต้น).** Read a weather map in four steps:

1. Find the pressure centres: air flows outward clockwise around **H** and inward anticlockwise around **L** in the Northern Hemisphere.
2. Compare isobar spacing near your station: the closer the lines, the stronger the wind.
3. Identify the nearest front: an approaching cold front brings thunderstorms and a sharp temperature drop, while a warm front brings prolonged light rain.
4. Read the wind barb: a northeasterly barb in the cool season means the Northeast Monsoon (ลมมรสุมตะวันออกเฉียงเหนือ), dry and cool; a southwesterly barb in the rainy season means the Southwest Monsoon (ลมมรสุมตะวันตกเฉียงใต้), humid and wet.

These two skills, reading symbols on a weather map and forecasting from it, are the practical core of `โลก ม.5 G2/12-13`.

### 3.6 Climate Zones and ENSO (เขตภูมิอากาศและ ENSO)

**Köppen climate classification** divides Earth into zones:

| Zone | Temperature | Precipitation |
|---|---|---|
| **Tropical** (เขตร้อนชื้น) | $>18\ ^\circ\text{C}$ | High, year-round |
| **Temperate** (เขตอบอุ่น) | Moderate, seasonal | Moderate |
| **Polar** (เขตขั้วโลก) | $<10\ ^\circ\text{C}$ | Low |
| **Arid** (เขตแห้งแล้ง) | Variable | Very low |

**El Niño–Southern Oscillation (ENSO)** (ปรากฏการณ์เอลนีโญ-ลานีญา):
- **El Niño** (เอลนีโญ): Warm Pacific water moves east → drought in Southeast Asia/Australia, heavy rain in South America
- **La Niña** (ลานีญา): Cold Pacific water intensifies → opposite effects
- Thailand's climate is significantly affected: El Niño brings drought, La Niña brings flooding

---

## 4 | Common Problem Types

### Type 1: Calculating Atmospheric Pressure at Altitude

> A weather balloon rises to $5{,}500$ m. If sea-level pressure is $1013$ hPa, estimate the pressure at that altitude.

**Solution:**

Use the rule of thumb: pressure halves approximately every $5.5$ km.

$$P \approx 1013 \times \frac{1}{2} = 506.5 \text{ hPa}$$

### Type 2: Relative Humidity Calculation

> A parcel of air at $25\ ^\circ\text{C}$ holds $15$ g/m³ of water vapor. The saturation capacity is $23$ g/m³. Calculate the relative humidity.

**Solution:**

$$RH = \frac{15}{23} \times 100\% = 65.2\%$$

### Type 3: Identifying Cloud Types from Weather Conditions

> A towering cloud with an anvil top produces lightning and heavy rain. Identify the cloud type.

**Solution:** This is a **cumulonimbus** (คิวมูโลนิมบัส), the only cloud type associated with thunderstorms. The anvil shape (รูปทั่ง) indicates it has reached the tropopause and spread horizontally.

### Type 4: Analyzing a Weather Map

> A station model shows a "H" over northern Thailand in winter. Predict the weather and explain the wind direction.

**Solution:** A high-pressure system brings **cool, dry, clear** weather. Air flows outward clockwise (Northern Hemisphere), so winds blow from the northeast, the **Northeast Monsoon** (ลมมรสุมตะวันออกเฉียงเหนือ), bringing cool dry air from China.

---

## 5 | Cross-Links

- [[../../Fundamental/20_Weather_and_Climate]]: foundation from ม.1-3
- [[07_Oceanography]]: ocean–atmosphere coupling drives ENSO
- [[08_Water_Cycle_and_Hydrology]]: precipitation connects atmosphere to hydrosphere
- [[10_Climate_Change_and_Environment]]: enhanced greenhouse effect changes climate zones
- [[../../Advance/Biology/16_Ecology|Biology: Ecology]]: climate determines biome distribution
