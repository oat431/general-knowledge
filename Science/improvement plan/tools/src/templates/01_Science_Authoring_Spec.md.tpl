---
type: authoring-spec
scope: "All SCI-WP work packages"
created: 2026-11-22
author: "Edu (Educator)"
tags: [improvement-plan, science, spec]
---

# Science Authoring Spec (shared by SCI-WP01 to SCI-WP13)

> Read this whole file before touching a note. Your WP brief adds the specifics: which files, which indicators, which content rules. Where the two disagree, the WP brief wins; tell the auditor in your Completion Report.

---

## 1 | Audience and Purpose

- **Readers:** Thai families. A parent opens a note to talk with a child about what the child is studying **this school year**, and a student uses it for self-study. The vault is a reference, not a lesson plan: no quizzes, no "in this lesson you will". Worked examples ("Common Problem Types") are welcome in Advance notes.
- **Language:** English narrative. Thai terms appear on first use, either inline in parentheses, e.g. "buoyant force (แรงพยุง)", or in the Key Terminology table. Thai must be correct Thai script, matching IPST textbook usage.
- **Source of truth for grade placement:** the official indicators (ตัวชี้วัด) and learning outcomes (ผลการเรียนรู้) quoted in your brief and in [[90_Science_Official_Indicators_Reference]]. Do **not** place topics by memory, by another country's curriculum, or by the old 2551 sequence. The IPST textbooks (free PDFs at ipst.ac.th) follow the same indicators and are the best content reference.

---

## 2 | Fundamental Note Template (`Science/Fundamental/`, ป.1–ม.3)

Existing notes already follow sections 2 onward; SCI-WP08 to SCI-WP11 **rebuild section 1** in the new format and leave the rest in place unless the brief says otherwise.

````markdown
---
tags:
  - science
  - fundamental
  - <subject e.g. physics>
  - <2-4 topic tags>
  - ipst
source: "IPST (สสวท.) Fundamental Science Curriculum, B.E. 2551 (2008, revised 2560/2017)"
created: <YYYY-MM-DD of first creation; keep the existing value>
updated: <YYYY-MM-DD, only when editing an existing note>
course_codes: ["ว111", "ว112", "ว113", "ว211", "ว212", "ว213"]
standards: [<exact list from your brief>]
---

# <English Title>: <Thai Title>

> *"<short quote>"* (<Author>)

<1-2 paragraph opening: what the topic is and how it grows from ป.1 to ม.3.>

---

## 1 | Grade Band Breakdown

> Grade placement follows the official 2560 indicators. A grade that is not listed has no indicators for this topic.

### ป.1–3 (Grades 1–3)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|
| **ป.1** | `ว1.1 ป.1/1-2` | <what is taught, in plain English> | <what the child does; Thai terms in parens> |

### ป.4–6 (Grades 4–6)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|

### ม.1–3 (Grades 7–9)

| Grade | Indicators | Scope | Key Skills |
|---|---|---|---|

---

## 2 | Key Terminology

| Thai | English | Notes |
|---|---|---|

## 3 | <Concept section>
...
## N-1 | Real-World Examples
## N | Cross-Links
- [[<existing note>]]: <one-line reason>
````

**Section 1 rules**

1. Every range listed under `standards:` must appear in section 1, written exactly as in the brief (`ว2.3 ม.3/1-9`: no space after ว, ASCII hyphen). Put each range in the row of **its own grade**.
2. A grade band with no indicators keeps its heading with one line: `_No indicators for this topic in ป.1–3; it starts at ป.5._`
3. "Scope" and "Key Skills" describe **what the indicators ask for**. Read the Thai indicator text; do not invent extra grade content. Enrichment beyond the indicators goes in later sections, marked "(enrichment)".
4. If content in sections 3+ is now taught at a different grade than the old text says, fix the grade mentions there too.

---

## 3 | Advance Note Template (`Science/Advance/<Subject>/`, ม.4–ม.6)

````markdown
---
tags:
  - <subject>
  - advance
  - <2-4 topic tags>
  - ipst
source: "IPST (สสวท.) <Subject> Curriculum B.E. 2551 (2008, revised 2560/2017)"
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD, only when editing>
course_codes: [<target codes from your brief>]
standards: [<core indicators homed here, from your brief; [] if none>]
outcomes: [<outcome cells from your brief, e.g. "ฟิสิกส์ ม.6 G4">]
---

# <English Title>: <Thai Title>

> *"<short quote>"* (<Author>)

<2 paragraphs: what the topic is and why it matters for Thai ม.ปลาย students.>

---

## 1 | Course Coverage

### ม.6 (ว303)

| Semester | Scope | Key Skills |
|---|---|---|
| **Semester 1** | ... | ... |

Official outcomes: `ฟิสิกส์ ม.6 G4/2-6`

---

## 2 | Key Terminology
| Thai | English | Symbol/Notes |
|---|---|---|

## 3 | Key Concepts
<### subsections with formulas in LaTeX, tables, one mermaid diagram where it helps>

## 4 | Common Problem Types
### Type 1: <name>
> <problem statement with numbers>

**Solution:**

$$<worked solution>$$

## 5 | Cross-Links
- [[<existing note>]]: <reason>
````

**Year labels (vault convention, not official school codes):** `course_codes` ว3S1/ว3S2/ว3S3 = ม.4/ม.5/ม.6, where S = 0 Physics, 1 Chemistry, 2 Biology, 3 Computing, 4 Earth Science. A note that spans two years lists both codes and has one `### ม.X (code)` heading per year. Enrichment notes (no official outcome) keep their codes and add `enrichment: true` and `outcomes: []`.

---

## 4 | Frontmatter Fields Added by This Plan

| Field | Where | Format | Example |
|---|---|---|---|
| `standards` | every science note | list of core indicator ranges; `[]` if none | `["ว2.3 ป.6/7-8", "ว2.3 ม.3/10-21"]` |
| `outcomes` | Advance Physics, Chemistry, Biology, Earth notes | list of outcome cells `<subject> <grade> G<n>` | `["ฟิสิกส์ ม.6 G4"]` |
| `enrichment` | Advance notes with no official outcome | `true` | `enrichment: true` |
| `updated` | any existing note you edit | date | `updated: 2026-11-30` |

Copy the exact `standards` / `outcomes` / `course_codes` block from your brief. The checker compares sets exactly. If you believe an assignment is wrong, keep the brief's value, explain in "Open questions", and the auditor will update the baseline data.

---

## 5 | Formatting Rules

1. **Colons, not em-dashes.** No `—` anywhere except an H1 that already uses it. Use `:` or `,`.
2. **Mermaid, not ASCII art.** New diagrams use `flowchart TD` / `flowchart LR`, every label quoted: `A["Label<br/>second line"]`. Avoid parentheses and `&` inside labels. `timeline` and `sequenceDiagram` are fine. If a note you own contains an ASCII flow or structure diagram in a code block, convert it to mermaid when practical (not gated; mention it in your report). Wave sketches and number lines may stay as they are.
3. **LaTeX:** inline `$...$`, display `$$...$$`, **single** backslashes (`\frac`, `\Delta`). In table cells, use `$...$`.
4. **Tables over paragraphs** wherever there is structure (terms, comparisons, grade rows).
5. **Wikilinks:** `[[NN_Name]]` with the exact basename of a note that **exists now**. To mention a note another WP is still creating, write its name in backticks (`` `24_Data_and_Information` ``); SCI-WP13 converts these after the notes exist. Inside tables, escape the alias pipe: `[[16_Light\|Light]]`.
6. **Thai QA:** `ความ` is ค+ว+า+ม (never `ควำ`); no doubled vowels (`ลััพ`); no Chinese, Japanese or Korean characters; no Latin letters glued inside Thai words.
7. **Units:** SI with Thai unit names where IPST uses them; numbers with `{,}` thousands separators inside LaTeX.
8. **Size:** new notes 7–14 KB; edits keep the note's existing structure and length roughly in proportion.
9. **Thai context:** prefer Thai examples (monsoon seasons, Gulf of Thailand gas fields, Mae Moh lignite, THEOS satellites, KidBright boards, Thai laws by their official Thai names).

---

## 6 | Scope Discipline

- Edit **only** the files your WP owns. The checker and the auditor both look at `git diff`.
- Do **not** edit `Audit/`, `body-of-knowledge/` (except SCI-WP13), `tools/`, or other WPs' briefs.
- Need a change elsewhere (a cross-link in someone else's note, a baseline mapping)? List it under **Hand-offs** in your Completion Report. SCI-WP13 collects baseline hand-offs.
- Do not rename or renumber existing notes: wikilinks across the vault depend on the names.

---

## 7 | Self-Check Before Submitting

```
python "Science/improvement plan/tools/science_check.py" --wp SCI-WP01        # your WP
python "Science/improvement plan/tools/science_check.py" --note 16_Light -v   # one note, show passes too
python "Science/improvement plan/tools/science_check.py" --coverage           # overall indicator coverage
```

The checker verifies G1–G6 (frontmatter sets, section-1 codes, content rules, links, formatting). It cannot judge accuracy or mermaid rendering: re-read your note once, end to end, before you submit.

If you can run Node, also parse your mermaid blocks (`npm install mermaid jsdom`, then call `mermaid.parse()` on each block). Otherwise say "mermaid not parsed" in the report and the auditor will do it.

---

## 8 | Completion Report Format

Fill the "Completion Report" section at the bottom of your WP file:

```markdown
## Completion Report

- **Owner:** <agent name>
- **Date:** YYYY-MM-DD
- **Files created:** <paths>
- **Files edited:** <paths>
- **Checker:** `--wp SCI-WPnn` → PASS (<n> pass, <n> warn, 0 fail)
- **Mermaid parsed:** yes / no
- **Hand-offs:** <changes needed in files you do not own, or "none">
- **Open questions:** <assignment disagreements, source doubts, or "none">
```
