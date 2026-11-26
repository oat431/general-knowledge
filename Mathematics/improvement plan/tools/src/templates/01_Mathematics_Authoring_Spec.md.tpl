---
type: authoring-spec
scope: "All MATH-WP work packages"
created: 2026-11-26
author: "Edu (Educator)"
tags: [improvement-plan, mathematics, spec]
---

# Mathematics Authoring Spec (shared by MATH-WP01 to MATH-WP08)

> Read this whole file before touching a note. Your WP brief adds the specifics: which files, which indicators, which content rules. Where the two disagree, the WP brief wins; tell the auditor in your Completion Report.

---

## 1 | Audience and Purpose

- **Readers:** Thai families. A parent opens a note to talk with a child about what the child is studying **this school year**, and a student uses it for self-study. The vault is a reference, not a lesson plan: no quizzes, no "in this lesson you will". Worked examples ("Common Problem Types") are expected in every note.
- **Language:** English narrative. Thai terms appear on first use, inline in parentheses, e.g. "factoring (การแยกตัวประกอบ)", or in the Key Terminology table. Thai must be correct Thai script, matching IPST textbook usage.
- **Source of truth for grade placement:** the official indicators (ตัวชี้วัด) and learning outcomes (ผลการเรียนรู้) quoted in your brief and in [[90_Mathematics_Official_Indicators_Reference]]. Do **not** place topics by memory, by another country's curriculum, or by the old 2551 sequence. The IPST textbooks (free PDFs at ipst.ac.th) follow the same indicators and are the best content reference.
- **Two layers at ม.4–ม.6:** core indicators (every student, few) and additional outcomes (science-math track). Advance notes serve both; see §3.

---

## 2 | Fundamental Note Template (`Mathematics/Fundamental/`, ป.1–ม.3)

Existing notes already follow sections 2 onward; MATH-WP04 to MATH-WP06 **rebuild section 1** in the new format and keep the rest unless the brief says otherwise. New notes (MATH-WP01 to MATH-WP03) use the whole template.

````markdown
---
tags:
  - mathematics
  - fundamental
  - <2-4 topic tags>
  - ipst
source: "IPST (สสวท.) Fundamental Mathematics Curriculum, B.E. 2551 (2008, revised 2560/2017)"
created: <YYYY-MM-DD of first creation; keep the existing value>
updated: <YYYY-MM-DD, only when editing an existing note>
course_codes: [<codes of the grades with indicators: ค111–ค116 = ป.1–ป.6, ค211–ค213 = ม.1–ม.3>]
standards: [<exact list from your brief>]
---

# <English Title>: <Thai Title>

> *"<short quote>"* (<Author>)

<1-2 paragraph opening: what the topic is and how it grows across the grades that teach it.>

---

## 1 | Grade Band Breakdown

> Grade placement follows the official 2560 indicators. A grade that is not listed has no indicators for this topic.

### ป.1–3 (Grades 1–3)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|
| **ป.3** | `ค1.1 ป.3/3-4` | <what is taught, in plain English> | <what the child does; Thai terms in parens> |

### ป.4–6 (Grades 4–6)

_No indicators for this topic in ป.4–6; it starts at ม.2._

### ม.1–3 (Grades 7–9)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|

---

## 2 | Key Terminology

| Thai | English | Notes |
|---|---|---|

## 3 | <Concept section>
...
## N-2 | Common Problem Types

### Type 1: <name>
> <problem statement with numbers>

**Solution:**

$$<worked solution>$$

## N-1 | Real-World Examples
## N | Cross-Links
- [[<existing note>]]: <one-line reason>
````

**Section 1 rules**

1. Every range listed under `standards:` must appear in a section-1 **table row whose first cell is that range's grade**, written exactly as in the brief (`ค1.1 ป.6/2-3`: no space after ค, ASCII hyphen). The checker fails a code that sits in another grade's row.
2. A grade band with no indicators keeps its heading with one line: `_No indicators for this topic in ป.1–3; it starts at ป.6._`
3. "Scope" and "Key Skills" describe **what the indicators ask for**. Read the Thai indicator text and the core-content callout in your brief; do not invent extra grade content. Material beyond the indicators may stay in later sections, marked "(enrichment)".
4. If sections 3+ mention a grade that now contradicts section 1, fix the mention.
5. Support notes (`standards: []`, e.g. [[04_Integers]], [[20_Mathematical_Processes]]) keep a section 1 but must not claim a grade the indicators contradict; state where the official home is.

---

## 3 | Advance Note Template (`Mathematics/Advance/`, ม.4–ม.6)

````markdown
---
tags:
  - mathematics
  - advance
  - <2-4 topic tags>
  - ipst
source: "IPST (สสวท.) Mathematics Curriculum B.E. 2551 (2008, revised 2560/2017)"
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD, only when editing>
course_codes: [<target codes from your brief>]
standards: [<core indicators homed here; [] if none>]
outcomes: [<additional outcomes homed here, e.g. "พีชคณิต ม.5 G3/1-2"; [] if none>]
---

# <English Title>: <Thai Title>

> *"<short quote>"* (<Author>)

<2 paragraphs: what the topic is and why it matters for Thai ม.ปลาย students.>

---

## 1 | Course Coverage

### ม.5 (ค302)

| Semester | Scope | Key Skills |
|---|---|---|
| **Semester 1** | ... | ... |

Official outcomes: `พีชคณิต ม.5 G3/1-2`

### Core indicators (every student)

`ค1.1 ม.5/1`: <one line on what the core course asks for, and in which year it is taught>

---

## 2 | Key Terminology
| Thai | English | Symbol/Notes |
|---|---|---|

## 3 | Key Concepts
<### subsections with formulas in LaTeX, tables, one mermaid diagram where it helps>

## 4 | Common Problem Types
### Type 1: <name>

## 5 | Cross-Links
````

**Year labels (vault convention, not official school codes):** `course_codes` ค301 / ค302 / ค303 = ม.4 / ม.5 / ม.6 of the science-math track. The year comes from the note's **additional outcomes**; a note with only core indicators takes the core grade. A note spanning two years lists both codes and has one `### ม.X (code)` heading per year. Each outcome code must sit under the heading of its own year. Core indicator codes go under "### Core indicators (every student)" (or under the year heading when the note has no outcomes). Enrichment notes (no official outcome) keep their codes and add `enrichment: true`, `outcomes: []`.

---

## 4 | Frontmatter Fields Added by This Plan

| Field | Where | Format | Example |
|---|---|---|---|
| `standards` | every mathematics note | list of core indicator ranges; `[]` if none | `["ค1.1 ป.6/2-3", "ค1.1 ม.1/3"]` |
| `outcomes` | every Advance note | list of additional outcome ranges `<strand> <grade> G<table>/<range>`; `[]` if none | `["พีชคณิต ม.5 G3/1-2"]` |
| `enrichment` | Advance notes with no official outcome | `true` | `enrichment: true` |
| `updated` | any existing note you edit | date | `updated: 2026-11-30` |

Strand short names in outcome codes: `พีชคณิต` = สาระจำนวนและพีชคณิต, `เรขาคณิต` = สาระการวัดและเรขาคณิต, `สถิติ` = สาระสถิติและความน่าจะเป็น, `แคลคูลัส` = สาระแคลคูลัส. `G1`–`G3` number the official outcome tables within a strand; outcome numbers restart in each table and grade.

Copy the exact `standards` / `outcomes` / `course_codes` block from your brief. The checker compares sets exactly. If you believe an assignment is wrong, keep the brief's value, explain it under "Open questions", and the auditor will update the baseline data.

---

## 5 | Formatting Rules

1. **Colons, not em-dashes.** No `—` anywhere except an H1 that already uses it. Use `:` or `,`.
2. **Mermaid, not ASCII art.** New diagrams use `flowchart TD` / `flowchart LR`, every label quoted: `A["Label<br/>second line"]`. Avoid parentheses and `&` inside labels. If a note you own contains an ASCII flow or structure diagram in a code block, convert it to mermaid when practical (not gated; mention it in your report). Number lines and long-division layouts may stay as they are.
3. **LaTeX:** inline `$...$`, display `$$...$$`, **single** backslashes (`\frac`, `\sqrt`, `\times`). Inside table cells, use `$...$`, and write `\vert` instead of a literal `|`.
4. **Worked examples:** every "### Type N" has numbers, a solution and a final answer. Recompute every answer before submitting; the auditor will.
5. **Tables over paragraphs** wherever there is structure (terms, comparisons, grade rows).
6. **Wikilinks:** `[[NN_Name]]` with the exact basename of a note that **exists now**. To mention a note another WP is still creating, write its name in backticks (`` `22_Polynomials_and_Factoring` ``); MATH-WP08 converts these after the notes exist. Inside tables, escape the alias pipe: `[[05_Fractions\|Fractions]]`. Note that `24_Systems_of_Linear_Equations` (Fundamental) and `24_Interest_and_Time_Value_of_Money` (Advance) share a number prefix: always use the full name.
7. **Thai QA:** `ความ` is ค+ว+า+ม (never `ควำ`); no doubled vowels; no Chinese, Japanese or Korean characters; no Latin letters glued inside Thai words.
8. **Numbers and units:** Thai units where IPST uses them (บาท, สตางค์, กิโลกรัม, ขีด, ลิตร); thousands separators `{,}` inside LaTeX.
9. **Size:** new notes 7–14 KB; edits keep the note's structure and length roughly in proportion.
10. **Thai context:** prefer Thai examples: baht prices at a 7-Eleven or market, BTS fares, bank deposit rates, land in ไร่, temperatures in Bangkok, the IPST textbook's own contexts.

---

## 6 | Scope Discipline

- Edit **only** the files your WP owns. The auditor checks `git diff --name-only` against your Scope.
- Do **not** edit `Audit/`, `body-of-knowledge/` (except MATH-WP08), `tools/`, the tracker, or other WPs' briefs.
- Need a change elsewhere (a cross-link in someone else's note, a baseline mapping)? List it under **Hand-offs** in your Completion Report. MATH-WP08 collects baseline hand-offs.
- Do not rename or renumber existing notes: wikilinks across the vault depend on the names.
- When a realignment moves a topic out of your note's grade rows (e.g. sets out of ม.1), keep the content as "(enrichment)" or point to the official home; do not delete it.

---

## 7 | Self-Check Before Submitting

```
python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP01                    # your WP
python "Mathematics/improvement plan/tools/math_check.py" --note 09_Ratios_and_Proportions -v # one note, show passes too
python "Mathematics/improvement plan/tools/math_check.py" --coverage                         # overall coverage
```

The checker verifies G1–G6 (frontmatter sets, section-1 codes in the right grade row, content rules, links, formatting). It cannot judge accuracy or mermaid rendering: re-read your note once, end to end, before you submit.

If you can run Node, also parse your mermaid blocks (`npm install mermaid jsdom`, then call `mermaid.parse()` on each block). Otherwise say "mermaid not parsed" in the report and the auditor will do it.

---

## 8 | Completion Report Format

Fill the "Completion Report" section at the bottom of your WP file:

```markdown
- **Owner:** <agent name>
- **Date:** YYYY-MM-DD
- **Files created:** <paths>
- **Files edited:** <paths>
- **Checker:** `=== MATH-WPnn: PASS (<n> pass, <n> warn, 0 fail)` (paste the line verbatim)
- **Mermaid parsed:** yes / no
- **Worked examples recomputed:** yes / no
- **Hand-offs:** <changes needed in files you do not own, or "none">
- **Open questions:** <assignment disagreements, source doubts, or "none">
```
