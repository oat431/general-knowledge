---
tags:
  - science
  - fundamental
  - computing
  - algorithms
  - programming
  - computational-thinking
  - ipst
source: "IPST (สสวท.) Fundamental Science Curriculum, B.E. 2551 (2008, revised 2560/2017)"
created: 2026-11-25
course_codes: ["ว111", "ว112", "ว113", "ว211", "ว212", "ว213"]
standards: ["ว4.2 ป.1/1-3", "ว4.2 ป.2/1-2", "ว4.2 ป.3/1-2", "ว4.2 ป.4/1-2", "ว4.2 ป.5/1-2", "ว4.2 ป.6/1-2", "ว4.2 ม.1/1-2", "ว4.2 ม.2/1-2", "ว4.2 ม.3/1"]
---

# Algorithms and Programming: อัลกอริทึมและการเขียนโปรแกรม

> *"Everyone should learn how to program a computer, because it teaches you how to think."* (Steve Jobs)

Computing Science (วิทยาการคำนวณ) starts long before a child touches a keyboard. In ป.1 the work is a maze drawn on paper: try a path, compare it with the last one, try again. By ม.3 the same student designs an application (แอปพลิเคชัน) that solves a problem in another subject, tests it and fixes what breaks.

This note covers the 18 problem-solving and programming indicators of ว4.2 from ป.1 to ม.3.

---

## 1 | Grade Band Breakdown

> Grade placement follows the official 2560 indicators. A grade that is not listed has no indicators for this topic.

### ป.1–3 (Grades 1–3)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|
| **ป.1** | `ว4.2 ป.1/1-3` | Trial and error (ลองผิดลองถูก) and comparison (การเปรียบเทียบ) on simple problems; steps shown as pictures, symbols or words; a first program from software or cards | Solves a paper maze, spots picture differences, packs a bag in order |
| **ป.2** | `ว4.2 ป.2/1-2` | Longer step sequences in pictures and symbols; a simple program and its errors | Orders cards into a working sequence; checks a program one instruction at a time |
| **ป.3** | `ว4.2 ป.3/1-2` | The word algorithm (อัลกอริทึม) first appears; programs that repeat; error checking | Writes the algorithm for cleaning the classroom; makes a character repeat |

### ป.4–6 (Grades 4–6)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|
| **ป.4** | `ว4.2 ป.4/1-2` | Logical reasoning (เหตุผลเชิงตรรกะ) to explain a program and predict its output; storyboard design | Predicts printed output from a starting state; draws a storyboard, then builds it |
| **ป.5** | `ว4.2 ป.5/1-2` | Conditions (เงื่อนไข) that cover every case; design, code and repair with simple logic | Sorts even and odd numbers, compares height and weight |
| **ป.6** | `ว4.2 ป.6/1-2` | Logic for everyday problems; variables, loops (วนซ้ำ) and conditions in one program | Builds a game or times-table program; finds a bug in a classmate's program |

### ม.1–3 (Grades 7–9)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|
| **ม.1** | `ว4.2 ม.1/1-2` | Abstraction (แนวคิดเชิงนามธรรม) in algorithm design; programs for mathematics and science | Separates essential details in a word problem; computes area, BMI or speed |
| **ม.2** | `ว4.2 ม.2/1-2` | Computational thinking (แนวคิดเชิงคำนวณ); Boolean logic and functions (ฟังก์ชัน) | Writes a grade calculator with functions; sorts a class list by height |
| **ม.3** | `ว4.2 ม.3/1` | One application (แอปพลิเคชัน) integrating another subject, through a full development cycle | Plans, builds, tests and presents a currency converter or a watering app |

---

## 2 | Key Terminology

| Thai | English | Notes |
|---|---|---|
| ลำดับขั้นตอน | Sequence of steps | Swap two steps and the result changes |
| ลองผิดลองถูก | Trial and error | Try, compare, keep what works |
| อัลกอริทึม | Algorithm | Finite, ordered, unambiguous steps |
| เหตุผลเชิงตรรกะ | Logical reasoning | Rules that cover every case |
| เงื่อนไข | Condition | if / else branch |
| วนซ้ำ | Loop | Repeat while or repeat n times |
| ตรวจหาข้อผิดพลาด | Debugging | Find, then fix |
| แนวคิดเชิงนามธรรม | Abstraction | Keep what matters, drop the rest |
| แนวคิดเชิงคำนวณ | Computational thinking | The ม.2 umbrella term |
| ฟังก์ชัน | Function | A named block that can be called again |
| แอปพลิเคชัน | Application | The ม.3 deliverable |

---

## 3 | Computational Thinking

The four ideas are taught separately and combined by ม.2. Abstraction (แนวคิดเชิงนามธรรม) is the one that changes a student: a ป.6 student follows a rule, a ม.1 student decides which facts belong in it.

```mermaid
flowchart TD
    CT["Computational Thinking<br/>แนวคิดเชิงคำนวณ"] --> A["Decomposition<br/>การแบ่งแยกปัญหา"]
    CT --> B["Pattern Recognition<br/>การจดจำรูปแบบ"]
    CT --> C["Abstraction<br/>แนวคิดเชิงนามธรรม"]
    CT --> D["Algorithm Design<br/>การออกแบบอัลกอริทึม"]
    A --> E["Smaller problems<br/>ปัญหาย่อยที่จัดการได้"]
    B --> F["Reuse a solution<br/>ที่เคยได้ผลมาก่อน"]
    C --> G["Keep only what matters<br/>เก็บเฉพาะสาระสำคัญ"]
    D --> H["Ordered steps<br/>ขั้นตอนที่เรียงลำดับ"]
    E --> I["Working solution<br/>วิธีแก้ปัญหาที่ใช้ได้"]
    F --> I
    G --> I
    H --> I
```

| Idea | Thai | Classroom example |
|---|---|---|
| Decomposition | การแบ่งแยกปัญหา | Sports Day becomes schedule, equipment, prizes |
| Pattern recognition | การจดจำรูปแบบ | The same loop prints a times table or a triangle of stars |
| Abstraction | แนวคิดเชิงนามธรรม | A route needs distance, traffic and rain, not house colours |
| Algorithm design | การออกแบบอัลกอริทึม | Washing dishes: scrape, soap, rinse, dry, stack |

---

## 4 | From Trial and Error to Algorithms

Each band climbs the same ladder, and nothing is skipped.

| Stage | What the child does | Thai term | First taught |
|---|---|---|---|
| Play and try | Attempts a maze, keeps the move that worked | ลองผิดลองถูก | ป.1 |
| Compare | Says which of two attempts is shorter or safer | การเปรียบเทียบ | ป.1 |
| Record the steps | Draws the winning path as pictures, arrows, symbols, words | ลำดับขั้นตอน | ป.1–ป.2 |
| Name the thing | Calls the ordered steps an algorithm | อัลกอริทึม | ป.3 |
| Reason about all cases | Uses a rule covering every case to explain and predict | เหตุผลเชิงตรรกะ | ป.4–ป.6 |
| Strip the detail | Removes everything that does not change the answer | แนวคิดเชิงนามธรรม | ม.1 |
| Combine the habits | Applies all of the above without being told to | แนวคิดเชิงคำนวณ | ม.2 |

**Unplugged first.** Unplugged activities (กิจกรรมไม่ใช้คอมพิวเตอร์) carry most of ป.1–ป.3: instruction cards (บัตรคำสั่ง) laid on the floor as a path, a robot classmate who follows spoken commands literally, a recipe written as numbered cards. No computer is needed to learn an algorithm, so a class with one shared tablet can teach all three ป.1 indicators.

---

## 5 | Programming by Grade Band

### 5.1 ป.1–ป.3: Blocks and Cards

Programming here is a sequence of pictures. A cat that walks three steps and says hello is four blocks, and the lesson is that order matters. The ป.3 indicator adds repetition: a character repeats an action without end, so the student sees that a loop is shorter than twelve copied blocks. Tools are examples, not requirements: instruction cards (บัตรคำสั่ง), Code.org or ScratchJr will do.

### 5.2 ป.4–ป.6: Scratch and the Storyboard

Scratch is common in Thai primary schools because it is free, runs in a browser and has Thai menus. The ป.4 indicator asks for design before coding, which is what the storyboard (สตอรีบอร์ด) is for: three or four panels, each naming the scene, the character, the words and the event that starts it. The block vocabulary grows with the grade: `when green flag clicked` and `next costume` in ป.4, `if ... then ... else` with sensing blocks in ป.5, `set variable` with `repeat` and `forever` in ป.6.

### 5.3 ม.1–ม.2: Python for Mathematics and Science

Text-based programming appears at ม.1 with Python, tied to another subject: area, BMI, motion equations. At ม.2 it adds functions and Boolean logic, so a formula is written once and called many times.

```python
def bmi(weight_kg, height_cm):
    return weight_kg / (height_cm / 100) ** 2

def bmi_label(value):
    # Thai and Asia-Pacific cut-offs: 23 is overweight, 25 is obese.
    if value < 18.5:
        return "ผอม"
    if value < 23:
        return "ปกติ"
    if value < 25:
        return "น้ำหนักเกิน"
    return "อ้วน"

for w, h in [(45, 155), (62, 170)]:
    value = bmi(w, h)
    print(round(value, 1), bmi_label(value))
```

The cut-offs matter in a Thai classroom: the Asia-Pacific scale flags overweight at BMI 23, while the international WHO scale waits until 25. A student who computes 24.0 is น้ำหนักเกิน, not อ้วน.

### 5.4 ม.3: An Application for Another Subject

The ม.3 indicator is one larger task: an application that integrates another subject. The official content suggests a currency converter, a tone-marking drill for Thai or an automatic watering system. The grade is not about harder syntax; it is a full cycle: define, design, build, test, present.

---

## 6 | Debugging

Debugging (ตรวจหาข้อผิดพลาด) is taught from ป.2 and repeated every year, because the skill is the same at every level: shrink the problem until the wrong step is visible.

| Step | Action | Question to ask |
|---|---|---|
| 1 | Read the message | What line or block is named? |
| 2 | Run one instruction at a time | Where does the result stop matching the plan? |
| 3 | Predict, then compare | What did I expect, and what appeared? |
| 4 | Change one thing only | Which single change made it worse or better? |

**Scratch example.** A cat should walk while the right arrow is held, but it takes one step and stops. The `move 10 steps` block sits outside the `forever` loop, so it runs once when the flag is clicked. Moving it inside the loop and wrapping it in `if key right arrow pressed` fixes it: the error was in the structure, not the number.

**Python example.** Four scores average wrongly:

```python
scores = [8, 7, 9, 10]
average = sum(scores) / 3      # wrong: there are 4 scores
print(average)                 # 11.33 instead of 8.5
```

The fix is `len(scores)` instead of `3`. A second classic: `input()` returns text, so `"5" + "3"` gives `"53"` until `int()` is applied. Both bugs are found by asking what type a value is. Then swap with a classmate and write a bug report naming the step, the expected result and the actual result.

---

## 7 | Worked Examples

### 7.1 An Algorithm as a Flowchart

The morning route to school, with one condition and one loop:

```mermaid
flowchart TD
    S["Start<br/>เริ่ม"] --> Q{"ฝนตกหรือไม่"}
    Q -->|"ตก"| U["พกร่ม<br/>Take an umbrella"]
    Q -->|"ไม่ตก"| N["ไม่ต้องพกร่ม<br/>No umbrella"]
    U --> L["ออกจากบ้าน<br/>Leave home"]
    N --> L
    L --> B["เดินไปป้ายรถเมล์<br/>Walk to the bus stop"]
    B --> W{"รถเมล์มาหรือยัง"}
    W -->|"ยังไม่มา"| B
    W -->|"มาแล้ว"| R["ขึ้นรถเมล์<br/>Board the bus"]
    R --> A["ถึงโรงเรียน<br/>Arrive at school"]
```

The loop at `W` makes this an algorithm rather than a list: the bus stop step repeats until its condition is true.

### 7.2 A Scratch Script in Words

A two-question quiz for ป.5. On green flag the sprite says the title, sets `score` to 0 and broadcasts `question1`. Question 1 asks `๗ x ๘ = ?` and adds 1 to `score` if the answer is 56; question 2 asks which way the sun rises and adds 1 for ตะวันออก. The sprite then says the score. The storyboard is three panels: title, question one, question two.

### 7.3 A Short Python Snippet

```python
def average(numbers):
    if not numbers:          # guard: an empty list would divide by zero
        return 0
    return sum(numbers) / len(numbers)

print(round(average([8, 7, 9, 10]), 2))   # 8.5
```

---

## 8 | Real-World Examples

| Situation | Problem in words | Algorithm or program |
|---|---|---|
| Route to school | Two ways, one shorter but flooded in September | Compare travel time on a rainy day, take the dry route, repeat each morning |
| OX game | Two players, one must win or draw | Check rows, columns and diagonals; if all full, draw |
| Ordering noodles | Price depends on size and extras | `total = base + extra`, with a condition for a large bowl |

Each row is a complete problem: an input, a rule and an output.

---

## 9 | Cross-Links

- [[01_Computational_Thinking]]: the ม.4 treatment of the same four ideas
- [[06_Algorithms]]: formal algorithm design, sorting and searching
- [[04_Programming_Fundamentals]]: variables and control flow at ม.4 depth
- [[22_Technology_and_Engineering]]: the design process the ม.3 application follows
- [[24_Data_and_Information]]: the inputs and outputs of every program here
- [[25_Digital_Safety_and_Media_Literacy]]: keeping accounts safe while coding
