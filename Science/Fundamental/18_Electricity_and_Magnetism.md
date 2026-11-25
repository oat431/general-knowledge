---
tags:
  - science
  - fundamental
  - physics
  - electricity
  - magnetism
  - ipst
source: "IPST (สสวท.) Fundamental Science Curriculum, B.E. 2551 (2008, revised 2560/2017)"
created: 2026-07-26
updated: 2026-11-25
course_codes: ["ว111", "ว112", "ว113", "ว211", "ว212", "ว213"]
standards: ["ว2.2 ป.3/3-4", "ว2.2 ป.6/1", "ว2.3 ป.3/2-3", "ว2.3 ป.6/1-6", "ว2.3 ม.3/1-9"]
---

# Electricity and Magnetism: ไฟฟ้าและแม่เหล็ก

> *"Electricity is the power that causes all natural phenomena not observed to be chemical."* (Thomas Edison)

Electricity and magnetism begin with simple observations: a magnet picks up an iron clip, a rubbed balloon lifts a piece of paper, a bulb lights when the circuit is closed. The 2560 indicators place magnets and electricity generation at ป.3, static electricity and simple circuits at ป.6, and quantitative circuits, electronic components and electricity costs at ม.3.

---

## 1 | Grade Band Breakdown

> Grade placement follows the official 2560 indicators. A grade that is not listed has no indicators for this topic.

### ป.1–3 (Grades 1–3)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|
| **ป.3** | `ว2.2 ป.3/3-4`<br>`ว2.3 ป.3/2-3` | Magnets and magnetic poles; how a generator works and where electricity comes from; uses and dangers of electricity | Classifying objects by magnetic attraction; naming poles and predicting what happens when poles meet; describing a generator (เครื่องกำเนิดไฟฟ้า) and its energy sources; proposing safe and economical use of electricity |

_ป.1 and ป.2 have no indicators for this topic; it starts at ป.3._

### ป.4–6 (Grades 4–6)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|
| **ป.6** | `ว2.2 ป.6/1`<br>`ว2.3 ป.6/1-6` | Static electricity from rubbed objects; parts of a simple circuit; circuit diagrams; cells in series; bulbs in series and parallel | Explaining electric force after rubbing; naming circuit components and their jobs (วงจรไฟฟ้าอย่างง่าย); drawing and building circuits; testing cells in series and bulbs in series and parallel; stating the benefits and limits of each |

_ป.4 and ป.5 have no indicators for this topic._

### ม.1–3 (Grades 7–9)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|
| **ม.3** | `ว2.3 ม.3/1-9` | Voltage, current and resistance; V-I graphs; measuring with voltmeters and ammeters; resistors in series and parallel; simple electronic components; electrical energy and cost; choosing appliances wisely | Calculating $V = IR$; plotting a V-I graph; analysing series and parallel circuits; drawing and building circuits with diodes, LEDs and transistors; calculating $W = Pt$ and a household electricity bill |

_ม.1 and ม.2 have no indicators for this topic._

---

## 2 | Key Terminology

| Thai | English | Notes |
|---|---|---|
| ไฟฟ้า | Electricity | Flow of electric charge |
| กระแสไฟฟ้า | Electric current | Flow of charge (A) |
| ความต่างศักย์ | Voltage | Potential difference (V) |
| ความต้านทาน | Resistance | Opposition to current (Ω) |
| วงจรไฟฟ้า | Electric circuit | Closed path for current |
| วงจรอนุกรม | Series circuit | One loop |
| วงจรขนาน | Parallel circuit | Separate branches |
| เซลล์ไฟฟ้า | Electric cell | Chemical source of voltage |
| แบตเตอรี่ | Battery | Several cells together |
| ตัวนำ | Conductor | Allows current to flow |
| ฉนวน | Insulator | Blocks current |
| แม่เหล็ก | Magnet | Object with a magnetic field |
| ขั้วแม่เหล็ก | Magnetic pole | North or south end |
| สนามแม่เหล็ก | Magnetic field | Region of magnetic force |
| ไฟฟ้าสถิต | Static electricity | Charge built up by rubbing |
| ตัวต้านทาน | Resistor | Limits current |
| ไดโอด | Diode | Lets current pass one way only |
| ไดโอดเปล่งแสง | Light-emitting diode (LED) | Diode that gives out light |
| ทรานซิสเตอร์ | Transistor | Electronic switch or amplifier |
| ตัวเก็บประจุ | Capacitor | Stores electric charge |
| กิโลวัตต์ชั่วโมง | Kilowatt-hour (kWh) | Unit of electrical energy |
| ค่าไฟฟ้า | Electricity bill | Cost of the energy used |

---

## 3 | Magnets (ป.3)

A magnet attracts objects made of iron, steel, nickel and cobalt, but not aluminium, copper, plastic or wood. This is the test for the ป.3 indicator: hold the magnet near the object and see whether it is pulled.

| Magnetic materials | Non-magnetic materials |
|---|---|
| Iron (เหล็ก), steel (เหล็กกล้า) | Aluminium (อะลูมิเนียม) |
| Nickel (นิกเกิล), cobalt (โคบอลต์) | Copper (ทองแดง), brass, plastic, wood |

Every magnet has two poles (ขั้วแม่เหล็ก): north (ขั้วเหนือ) and south (ขั้วใต้). Like poles repel and unlike poles attract. A freely hanging magnet always turns to point north and south, which is how a compass works.

Magnetic field lines leave the north pole and enter the south pole outside the magnet:

```mermaid
flowchart LR
    N["ขั้วเหนือ N<br/>North pole"] -->|"เส้นสนามแม่เหล็ก<br/>Field lines outside"| S["ขั้วใต้ S<br/>South pole"]
```

The Earth itself behaves like a giant magnet, which is why a compass needle lines up north-south.

---

## 4 | Static Electricity (ป.6)

When two different materials are rubbed together, electrons move from one to the other. The object that gains electrons becomes negatively charged, and the one that loses electrons becomes positively charged. This charge is static electricity (ไฟฟ้าสถิต).

A balloon rubbed on hair attracts small paper pieces, and two balloons rubbed the same way repel each other.

The electric force (แรงไฟฟ้า) is strongest when the objects are close and the charge is large. It can be a nuisance, making clothes cling or giving a small shock on a car door, and a danger near fuel, which is why fuel trucks are earthed.

---

## 5 | Electric Circuits (ป.6)

A simple circuit (วงจรไฟฟ้าอย่างง่าย) needs four parts:

| Part | Thai | Job |
|---|---|---|
| Cell or battery | เซลล์ไฟฟ้า, แบตเตอรี่ | Provides the voltage |
| Wire | สายไฟ | Carries the current |
| Bulb | หลอดไฟ | Uses the electrical energy |
| Switch | สวิตช์ | Opens or closes the circuit |

```mermaid
flowchart LR
    B["แบตเตอรี่<br/>Battery"] -->|"ให้แรงดัน<br/>Provides voltage"| S["สวิตช์<br/>Switch"]
    S -->|"เปิด-ปิด<br/>On and off"| L["หลอดไฟ<br/>Light bulb"]
    L -->|"ใช้พลังงาน<br/>Uses energy"| B
```

A circuit diagram uses standard symbols: a long and a short line for a cell, a circle with a cross for a bulb, and a break with a slanted line for a switch.

### 5.1 Cells in series

Cells placed in series (อนุกรม) add their voltages: two 1.5 V cells give 3 V. The bulbs glow more brightly, but the cells run down faster.

### 5.2 Bulbs in series and parallel

| Feature | Series (อนุกรม) | Parallel (ขนาน) |
|---|---|---|
| Path | Single loop | More than one branch |
| Current | Same everywhere | Splits at each junction |
| Voltage | Shared between bulbs | Same across each branch |
| One bulb removed | The whole circuit goes out | The others stay lit |
| Brightness | Dimmer with more bulbs | Each bulb stays bright |

Household wiring uses parallel circuits so that each lamp and socket can be switched independently.

---

## 6 | How Electricity is Generated (ป.3)

A generator (เครื่องกำเนิดไฟฟ้า) turns motion into electrical energy: water, steam or wind spins a turbine, which turns a magnet inside a coil. The energy source behind the turbine can be:

| Source | Thai | Notes |
|---|---|---|
| Natural gas | แก๊สธรรมชาติ | Largest source of Thai electricity |
| Coal and lignite | ถ่านหิน ลิกไนต์ | Mae Moh in Lampang |
| Water | พลังงานน้ำ | Dams such as Bhumibol |
| Solar | พลังงานแสงอาทิตย์ | Growing fast, no fuel |
| Wind | พลังงานลม | Few suitable sites |
| Biomass | ชีวมวล | Rice husks, bagasse |

Using electricity economically means switching off what is not in use, choosing efficient appliances and not leaving chargers plugged in. Using it safely means keeping water away from sockets, never overloading a power strip, and asking an adult to repair a damaged cable.

---

## 7 | Ohm's Law and Resistance (ม.3)

### 7.1 The relationship

$$V = IR$$

Where $V$ is voltage (V), $I$ current (A) and $R$ resistance (Ω).

$$I = \frac{V}{R} \qquad R = \frac{V}{I}$$

**Example:** a 12 V battery connected to a 4 Ω resistor:

$$I = \frac{12}{4} = 3 \text{ A}$$

### 7.2 Measuring and graphing

A voltmeter (โวลต์มิเตอร์) is connected in parallel across the component, and an ammeter (แอมมิเตอร์) in series with it. Plotting current against voltage for a fixed resistor gives a straight line through the origin; the slope is $1/R$. A bulb gives a curve because its resistance rises as the filament gets hotter.

---

## 8 | Resistors in Series and Parallel (ม.3)

### 8.1 Series

$$R_T = R_1 + R_2 + R_3$$
$$I_T = I_1 = I_2 = I_3$$
$$V_T = V_1 + V_2 + V_3$$

### 8.2 Parallel

$$\frac{1}{R_T} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3}$$
$$I_T = I_1 + I_2 + I_3$$
$$V_T = V_1 = V_2 = V_3$$

Adding resistors in series increases the total resistance. Adding them in parallel decreases it, because there are more paths for the current.

---

## 9 | Electrical Power, Energy and Cost (ม.3)

### 9.1 Power

$$P = IV$$

$$P = I^2R \qquad P = \frac{V^2}{R}$$

Where $P$ is power (W), $I$ current (A) and $V$ voltage (V).

### 9.2 Electrical energy

$$W = Pt$$

Where $W$ is energy (J), $P$ power (W) and $t$ time (s). Household energy is sold in kilowatt-hours:

$$1 \text{ kWh} = 3{,}600{,}000 \text{ J} = 3.6 \text{ MJ}$$

### 9.3 Calculating the electricity bill

$$\text{Energy (kWh)} = \frac{\text{Power (W)} \times \text{time (h)}}{1000}$$

$$\text{ค่าไฟฟ้า} = \text{Energy (kWh)} \times \text{price per unit}$$

**Example:** a 100 W bulb used 5 hours a day for 30 days:

$$W = 0.1 \text{ kW} \times 150 \text{ h} = 15 \text{ kWh}$$

At about 4 baht per unit, the bill for that bulb is about 60 baht. A 1,200 W air conditioner used 8 hours a day gives 288 kWh, about 1,150 baht, which is why efficient appliances matter.

---

## 10 | Electronic Components (ม.3)

| Component | Thai | What it does | Where you meet it |
|---|---|---|---|
| Resistor | ตัวต้านทาน | Limits current, sets voltage | Every circuit board |
| Diode | ไดโอด | Allows current in one direction only | Phone charger, rectifier |
| LED | ไดโอดเปล่งแสง | Emits light when current flows the right way | Torch, indicator lamp, screen |
| Transistor | ทรานซิสเตอร์ | Switches or amplifies a signal | Amplifier, computer chip |
| Capacitor | ตัวเก็บประจุ | Stores and releases charge | Smoothing supply, camera flash |

A diode has a marked end (the cathode); current flows from the anode to the cathode. An LED must be connected the right way round, with a resistor in series to limit the current, or it will burn out. In a transistor, a small base current controls a larger collector-emitter current, the basis of every electronic switch.

```mermaid
flowchart LR
    B["แบตเตอรี่ 9 V<br/>Battery"] --> S["สวิตช์<br/>Switch"]
    S --> R["ตัวต้านทาน 330 Ω<br/>Resistor"]
    R --> D["ไดโอดเปล่งแสง<br/>LED"]
    D --> B
```

Following the ป.6 circuit rules, this series loop lights the LED when the switch is closed and the diode is the right way round. Reversing the diode stops the current, which is exactly how a diode protects a circuit from being connected the wrong way.

---

## 11 | Electromagnetism and Induction (enrichment)

Wrapping wire around an iron core and passing a current makes an electromagnet (แม่เหล็กไฟฟ้า); its strength grows with the number of turns, the current and the core material. Electric bells, scrap-yard cranes and MRI machines use this idea.

Faraday's law goes further: a changing magnetic field induces a voltage in a conductor, which is the principle of the generator, the motor, the transformer and the microphone.

---

## 12 | Electrical Safety

| Safety measure | Thai | Purpose |
|---|---|---|
| Fuse or breaker | ฟิวส์, เบรกเกอร์ | Breaks the circuit when the current is too high |
| Earth wire | สายดิน | Sends fault current to the ground |
| Insulation | ฉนวน | Prevents contact with a live wire |
| RCD | เครื่องตัดไฟรั่ว | Detects current leaking to earth |

---

## 13 | Real-World Examples

1. **Household wiring:** parallel circuits for independent operation.
2. **Christmas lights:** old series strings versus modern parallel strings.
3. **Electric trains:** motors convert electrical energy to kinetic energy.
4. **Electricity bill:** kWh and the price per unit decide the monthly cost.
5. **LED bulb:** a diode that turns electrical energy into light with little heat.

---

## 14 | Cross-Links

- [[14_Energy]]: electrical energy and energy sources
- [[16_Light]]: electromagnetic waves and light sources
- [[13_Forces_and_Motion]]: magnetic and electric forces
- [[22_Technology_and_Engineering]]: electrical technology
