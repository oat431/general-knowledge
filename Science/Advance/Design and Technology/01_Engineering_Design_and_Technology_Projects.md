---
tags:
  - design-and-technology
  - advance
  - engineering-design
  - technology-project
  - ipst
source: "IPST (สสวท.) Design and Technology Curriculum B.E. 2551 (2008, revised 2560/2017)"
created: 2026-11-25
updated: 2026-11-25
course_codes: []
standards: ["ว4.1 ม.4/1-5", "ว4.1 ม.5/1"]
---

# Engineering Design and Technology Projects: การออกแบบเชิงวิศวกรรมและโครงงานเทคโนโลยี

> *"Design is not just what it looks like and feels like. Design is how it works."* (Steve Jobs)

In ม.4 and ม.5 the Design and Technology strand (สาระการออกแบบและเทคโนโลยี) leaves the single classroom problem behind. Students analyse technology as a system with subsystems, judge its effects on people, society, the economy and the environment, and work on problems that have no single owner and no obvious answer. The tools change as well: CAD, simulation, microcontrollers, sensors and a networked dashboard.

The course ends in a project (โครงงาน): ม.5/1 asks students to apply knowledge and skills from several fields, with the resources around them, to solve a problem or improve a piece of work. This note explains each indicator and works through one community example.

---

## 1 | Course Coverage

### ม.4

| Semester | Scope | Key Skills |
|---|---|---|
| **Semester 1** | Technology as a system and its subsystems; drivers of technological change; impact on people, society, the economy and the environment; complex problem analysis; design with software; planning | Analyse a system; state a complex problem; compare solutions; draw in CAD; build a plan and a budget |
| **Semester 2** | Prototypes and test plans; failure analysis and iteration; complex technology: microcontrollers, sensors, IoT, 3D printing, laser cutting; workshop safety; presentation | Test against criteria; keep a reason log; iterate; document; present and defend |

Official outcomes: none recorded for ว4.1; the six core indicators in `standards` are the official targets.

### ม.5

| Semester | Scope | Key Skills |
|---|---|---|
| **Semester 1** | The technology project (โครงงาน): survey a situation, choose a topic, research, design, plan, build, test, improve, present | Run a full project cycle; manage time and budget; write documentation; answer questions from a panel |

---

## 2 | Key Terminology

| Thai | English | Symbol/Notes |
|---|---|---|
| เทคโนโลยี | Technology | A product or a method made for a purpose |
| ระบบทางเทคโนโลยี | Technological system | Input, process, output, feedback |
| กระบวนการออกแบบเชิงวิศวกรรม | Engineering design process | The six-step cycle |
| เงื่อนไข | Constraint | Budget, time, law, safety |
| ทรัพยากร | Resource | People, material, tools, data |
| ทรัพย์สินทางปัญญา | Intellectual property | Copyright, patents, trademarks |
| ซอฟต์แวร์ช่วยในการออกแบบ | Design software | CAD, simulation, drawing |
| การพิมพ์สามมิติ | 3D printing | Additive manufacturing |
| ต้นแบบ | Prototype | First full working model |
| โครงงาน | Project | Extended design work |

---

## 3 | Technology, Science and Mathematics

Technology is not applied science only. Science supplies knowledge of what is possible, mathematics supplies the language for predicting and comparing, and technology supplies the tools that make new science possible: the microscope and the weather satellite both changed what scientists could see.

| Field | What it contributes | Example in a project |
|---|---|---|
| Physics | Forces, energy, electric circuits | Torque for a robot arm, resistor for an LED |
| Chemistry | Materials, batteries, corrosion | Choosing plastic or aluminium for a wet enclosure |
| Biology | Living systems, agriculture, health | Soil moisture needs of a plant, PM2.5 and lungs |
| Mathematics | Ratio, geometry, statistics, optimisation | Gear ratio, tolerance, average of ten readings |
| Computing | Control, data, communication | Firmware, dashboard, alerts |

ม.4/1 also asks for an assessment of impact (ผลกระทบ) before a technology is adopted; a simple impact matrix keeps the four dimensions visible, and the weighting must be stated.

| Dimension | Question | Indicator | Example: flood alert |
|---|---|---|---|
| People | Who is helped, who is harmed? | Users reached, accidents avoided | Residents get 30 minutes of warning |
| Society | Does it change how people act? | Trust, equity, privacy | Alerts must reach elderly people without a smartphone |
| Economy | What does it cost and save? | Cost per unit, damage avoided | 1,650 baht per node |
| Environment | What does it take and leave? | Energy, waste, materials | Solar power, recyclable enclosure |

---

## 4 | Complex Problems

A complex problem has many stakeholders, an unclear boundary, conflicting criteria and uncertain data. The method is to reduce the uncertainty before building anything.

| Step | Tool | Output |
|---|---|---|
| Map the situation | Stakeholder map (แผนที่ผู้มีส่วนได้ส่วนเสีย) | Who is affected and who decides |
| Define the problem | Problem statement: who, what, where, when, how much | One paragraph with numbers |
| Find the causes | Five whys, fishbone diagram (ผังก้างปลา) | Root causes, not symptoms |
| Set the boundary | System boundary and excluded items | What the project will not solve |
| Synthesise methods | Comparison of existing techniques | A chosen combination, with reasons |

Synthesis (การสังเคราะห์) combines known methods into a new procedure: calibration from one paper, an enclosure from a product, alert logic from another system, then a test of the combination here.

Intellectual property (ทรัพย์สินทางปัญญา) is checked before the design is fixed. Search the Department of Intellectual Property (กรมทรัพย์สินทางปัญญา) database, read the claims of any close patent, and record the search date. Use open-source libraries under their licences, credit every drawing, and ask the community before using local knowledge such as a weaving pattern or a herbal recipe. A school project may copy a principle, not a protected design.

---

## 5 | Designing with Software

Design software (ซอฟต์แวร์ช่วยในการออกแบบ) turns an idea into something that can be measured, shared and manufactured.

| Tool type | Use | Examples |
|---|---|---|
| 2D vector drawing | Layouts, laser cutting, posters | Inkscape, Illustrator |
| 3D parametric CAD | Parts, assemblies, dimensions | Fusion 360, FreeCAD, SolidWorks, Tinkercad |
| Circuit design | Schematic and PCB | KiCad, Fritzing, Tinkercad Circuits |
| Simulation | Stress, airflow, motion | Finite element analysis, computational fluid dynamics |
| Planning | Tasks, time, budget | Spreadsheet, Gantt chart |

A technical drawing follows rules: orthographic views (front, top, side), a scale, a title block, dimensions with units, and tolerances where the fit matters. A part drawn without tolerances cannot be checked after printing.

$$\text{tolerance} = \frac{x_{\text{measured}} - x_{\text{nominal}}}{x_{\text{nominal}}} \times 100\%$$

Planning belongs here because software exposes the plan: a work breakdown lists every task, a Gantt chart (แผนภูมิแกนต์) places them on a calendar, and a bill of materials lists each part, quantity, price and supplier. Each task needs an owner and a due date.

---

## 6 | Testing, Reasoning and Iteration

A test plan is written before the prototype is finished, so that the test cannot drift towards the result the team wants. It states the objective, the method and instrument, the number of trials, the pass criterion and where the result is recorded.

Failure analysis starts from evidence. The team writes the symptom, lists possible causes with a fishbone diagram, tests the cheapest cause first, and records what was ruled out. A version log keeps the history:

| Version | Change | Test result | Decision |
|---|---|---|---|
| 0.1 | First circuit on a breadboard | Pump ran, sensor drifted | Keep the circuit, change the sensor mount |
| 0.2 | Sensor in a stilling tube | Drift reduced from 12 to 3 percent | Keep |
| 1.0 | Enclosure printed, cable glands fitted | 18 of 20 alerts correct | Release for the school trial |

Reasoning is written as claim, evidence, reasoning: the decision, the measured result, and why the result supports the decision. This is the structure of a science report and of a good presentation answer.

---

## 7 | Complex Technology

| Technology | What it does | School use | Safety note |
|---|---|---|---|
| Microcontroller (ไมโครคอนโทรลเลอร์) | Reads inputs, runs a program, drives outputs | Controller for a sensor node | Use 3.3 V or 5 V logic, never mains |
| Sensor (เซนเซอร์) | Measures a physical quantity | Water level, dust, temperature | Calibrate against a known standard |
| IoT (อินเทอร์เน็ตของสรรพสิ่ง) | Connects devices to a network | Remote dashboard and alerts | Protect the Wi-Fi password and personal data |
| 3D printing (การพิมพ์สามมิติ) | Builds a part layer by layer | Enclosures, brackets, gears | Ventilate, avoid touching the hot nozzle |
| Laser cutting (เครื่องตัดเลเซอร์) | Cuts and engraves sheet material | Acrylic cases, wooden frames | Never cut PVC, watch the flame |
| CAD and simulation | Predicts before building | Fit checks, stress checks | A model is not a test |

An IoT system has four layers: sensor node, gateway, cloud and dashboard; a fault in one looks like a fault in another, so each needs its own test.

Safety here is about energy as well as tools: a car battery can deliver a dangerous current, a lithium cell can catch fire if punctured, and a laser cutter needs fume extraction. Every high-current circuit is fused and every battery is charged under supervision.

---

## 8 | The Technology Project (ม.5)

A project (โครงงาน) is assessed on the process as much as on the product. The six steps of the engineering design process (กระบวนการออกแบบเชิงวิศวกรรม) become a calendar.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#19362D','primaryTextColor':'#CDD3D1','primaryBorderColor':'#1FB854','lineColor':'#1FB854','background':'#1B1717','mainBkg':'#19362D','clusterBkg':'#161212','edgeLabelBackground':'#161212','titleColor':'#1FB854','fontSize':'14px'}}}%%
flowchart TD
    P1["Survey a situation<br/>สำรวจสถานการณ์ปัญหา"] --> P2["Choose the topic<br/>กำหนดหัวข้อโครงงาน"]
    P2 --> P3["Research and ideas<br/>รวบรวมข้อมูลและแนวคิด"]
    P3 --> P4["Design the solution<br/>ออกแบบแนวทางแก้ปัญหา"]
    P4 --> P5["Plan and build<br/>วางแผนและดำเนินการ"]
    P5 --> P6["Test and improve<br/>ทดสอบและปรับปรุง"]
    P6 -->|"defect found"| P4
    P6 --> P7["Present<br/>นำเสนอ"]
```

A project may take four forms: a product such as a flood alert node, a process such as a new market sorting step, a service such as a clinic booking system, or a study such as a dust map of the school.

Documentation is part of the deliverable: proposal, logbook (บันทึกโครงงาน), drawings, bill of materials, test tables, photographs of each version and a final report. The presentation shows the problem, users, design, test evidence and cost, then answers questions with evidence rather than opinion.

### Worked Example: Community Flood Alert (ระบบแจ้งเตือนน้ำท่วม)

| Part | Decision | Reason |
|---|---|---|
| Problem | A canal-side community gets no warning before the road floods | Interviews with 12 households and the tessaban |
| Users | Residents, tessaban officers, school | Three groups with different needs |
| Requirement | Alert 30 minutes before the road reaches 20 cm | The time needed to move cars and goods |
| Sensor | Ultrasonic distance sensor above the water | No contact with dirty water, cheap, replaceable |
| Controller | ESP32 board with Wi-Fi | Enough pins, built-in network, low cost |
| Power and enclosure | 18 V solar panel, charge controller, 12 V battery, 3D printed box with a drip shield | No mains supply, rain must be kept out |
| Alert | LINE message to the tessaban group, local siren | Most residents already use LINE |
| Cost | 1,650 baht per node | Within the school budget |

Test results: 18 of 20 alerts were correct; two false alarms came from ripples on the water. A stilling tube and ten-reading averages reduced the error to 3 percent. The extension (การพัฒนาต่อยอด) is a second node upstream, so the warning can be sent earlier, and a public dashboard for the tessaban.

---

## 9 | Cross-Links

- [[22_Technology_and_Engineering]]: the ม.1 to ม.3 foundation
- [[01_Computational_Thinking]]: decomposition, abstraction and algorithms for the control program
- [[01_Measurement_and_Scientific_Method]]: uncertainty, calibration and honest test reports
- [[18_Electricity_and_Magnetism]]: circuits, power supplies and motors
- [[14_Energy]]: energy budget for a solar-powered node
- [[13_Forces_and_Motion]]: structures, torque and mechanisms
