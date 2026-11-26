---
type: improvement-plan
scope: "Mathematics (ป.1–ม.6) against the official 2560 standards"
created: 2026-11-26
author: "Edu (Educator)"
source_audit: "Audit/knowledge_audit_20261126_math-standards.md"
baseline: "body-of-knowledge/Mathematics/Mathematics - Overview.md"
status: open
tags: [improvement-plan, mathematics, work-orders]
---

# Mathematics Improvement Plan (2026-11-26)

> **What this is:** the work orders that close the findings of [[knowledge_audit_20261126_math-standards]]. Each work package (WP) is a self-contained brief an agent can pick up, implement, self-check, and hand back for audit.
> **Baseline:** [[Mathematics - Overview]] (what the curriculum requires) · **Audit:** [[knowledge_audit_20261126_math-standards]] (how well the vault covers it) · **This folder:** what to build and how to prove it is done.
> **Sister plan:** [[00_Science_Improvement_Plan]] used the same structure and closed 15 of 15 findings; its re-audit lessons are built into the gates below.

---

## 1 | Folder Responsibilities

| Folder | Job | Who edits it |
|---|---|---|
| `body-of-knowledge/` | Baseline facts: standards, indicators, which note maps to which cell | **Only MATH-WP08** during this plan |
| `Audit/` | Dated judgments: coverage marks, findings, re-audits | **Only the auditor (Edu)** |
| `Mathematics/improvement plan/` | Work orders, shared spec, checker tool | Implementers edit only their WP's **Completion Report** (the orchestrator updates the tracker) |
| `Mathematics/` (except `improvement plan/`) | The notes themselves | Implementers, limited to the files their WP owns |

---

## 2 | How to Work a Package

```mermaid
flowchart LR
    A["Pick a ⬜ Ready WP<br/>whose dependencies are met"] --> B["Orchestrator sets<br/>Owner + 🔄 In progress"]
    B --> C["Read the shared spec<br/>01_Mathematics_Authoring_Spec"]
    C --> D["Build or edit<br/>owned files only"]
    D --> E["Run the checker<br/>--wp MATH-WPnn"]
    E -->|"FAIL"| D
    E -->|"PASS"| F["Fill the Completion Report<br/>status 🟦 Submitted"]
    F --> G["Auditor re-audits"]
    G -->|"rework"| D
    G -->|"accepted"| H["Auditor sets ✅ Audited"]
```

1. **Claim:** pick a ⬜ WP whose "Depends on" is satisfied. One agent per WP; one WP per agent at a time. The orchestrator (or the user) writes the owner into the tracker: agents do not edit this table, because parallel edits to one table drop rows.
2. **Read:** [[01_Mathematics_Authoring_Spec]] (templates, frontmatter, formatting, Thai QA) and your WP brief. Indicator text lives in the brief and in [[90_Mathematics_Official_Indicators_Reference]]; you do not need the PDF.
3. **Build:** edit **only the files listed in your WP's Scope**. If you need a change elsewhere, write it under "Hand-offs" in your Completion Report.
4. **Self-check:** run the checker until it prints a PASS line with 0 fail:
   ```
   python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP01
   ```
5. **Submit:** fill the Completion Report at the bottom of your WP file (files touched, the checker's PASS line verbatim, hand-offs, open questions).
6. **Never** set ✅ yourself, edit `Audit/`, edit `tools/`, edit `body-of-knowledge/` (unless you own MATH-WP08), or run state-changing git commands (all agents share one working tree).

### Status legend

| Mark | Meaning | Set by |
|---|---|---|
| ⬜ Ready | Not started; dependencies met or none | Plan |
| 🔄 In progress | Claimed; owner named | Orchestrator |
| 🟦 Submitted | Checker PASS + report filled; waiting for audit | Orchestrator, from the report |
| ↩️ Rework | Auditor found issues; see the WP's Audit Notes | Auditor |
| ✅ Audited | Accepted in a re-audit | **Auditor only** |
| ⛔ Blocked | Cannot proceed; reason in the report | Anyone |

---

## 3 | Tracker

| WP | Title | Closes | Priority | Depends on | Owner | Status |
|---|---|---|---|---|---|---|
| [[MATH-WP01_Lower_Secondary_Algebra\|MATH-WP01]] | Lower-secondary algebra: four new notes | F1, F8 | P1 | none | | ⬜ Ready |
| [[MATH-WP02_Lower_Secondary_Geometry\|MATH-WP02]] | Lower-secondary geometry: four new notes | F2, F8 | P1 | none | | ⬜ Ready |
| [[MATH-WP03_Money_Math\|MATH-WP03]] | Money math: time and money (ป.2–ป.4), interest and the time value of money (ม.5) | F3, F4, F8 | P2 | none | | ⬜ Ready |
| [[MATH-WP04_Realign_Numbers\|MATH-WP04]] | Realign numbers and operations (Fundamental 01–09) | F6, F8 | P1 | none | | ⬜ Ready |
| [[MATH-WP05_Realign_Algebra_and_Geometry\|MATH-WP05]] | Realign algebra, geometry and measurement (Fundamental 10–16) | F1, F2, F6, F8 | P1 | none | | ⬜ Ready |
| [[MATH-WP06_Realign_Data_and_Processes\|MATH-WP06]] | Realign data, chance and processes (Fundamental 17–20) | F5, F6, F8 | P1 | none | | ⬜ Ready |
| [[MATH-WP07_Advance_Metadata_and_Years\|MATH-WP07]] | Advance metadata, year alignment and content patches | F4, F7, F8 | P2 | MATH-WP03 claimed (file ownership settled) | | ⬜ Ready |
| [[MATH-WP08_Baseline_Sync\|MATH-WP08]] | Baseline sync (body-of-knowledge) and README | F9 | P3 | all other WPs 🟦 Submitted or ✅ | | ⬜ Ready |

### Dependency order

```mermaid
flowchart TD
    subgraph P1["Priority 1: start now, in parallel"]
        W1["MATH-WP01<br/>Lower-secondary algebra"]
        W2["MATH-WP02<br/>Lower-secondary geometry"]
        W4["MATH-WP04<br/>Realign numbers 01–09"]
        W5["MATH-WP05<br/>Realign 10–16"]
        W6["MATH-WP06<br/>Realign 17–20"]
    end
    subgraph P2["Priority 2"]
        W3["MATH-WP03<br/>Money math"]
        W7["MATH-WP07<br/>Advance metadata and years"]
    end
    W8["MATH-WP08<br/>Baseline sync"]
    W3 --> W7
    W1 --> W8
    W2 --> W8
    W4 --> W8
    W5 --> W8
    W6 --> W8
    W7 --> W8
```

MATH-WP07 only needs MATH-WP03 to be **claimed** (it creates the one new Advance note), not finished. MATH-WP08 runs last because it writes the baseline links to every new note.

### New notes created by this plan

| New note | Folder | Created by |
|---|---|---|
| `21_Exponents_and_Scientific_Notation` | `Mathematics/Fundamental/` | MATH-WP01 |
| `22_Polynomials_and_Factoring` | `Mathematics/Fundamental/` | MATH-WP01 |
| `23_Quadratic_Equations_and_Functions` | `Mathematics/Fundamental/` | MATH-WP01 |
| `24_Systems_of_Linear_Equations` | `Mathematics/Fundamental/` | MATH-WP01 |
| `25_Time_and_Money` | `Mathematics/Fundamental/` | MATH-WP03 |
| `26_Geometric_Constructions` | `Mathematics/Fundamental/` | MATH-WP02 |
| `27_Geometric_Transformations` | `Mathematics/Fundamental/` | MATH-WP02 |
| `28_Similarity_and_Trigonometric_Ratios` | `Mathematics/Fundamental/` | MATH-WP02 |
| `29_Circle_Theorems` | `Mathematics/Fundamental/` | MATH-WP02 |
| `24_Interest_and_Time_Value_of_Money` | `Mathematics/Advance/` | MATH-WP03 |

Until a new note exists, other WPs mention it in backticks (`` `22_Polynomials_and_Factoring` ``), not as a wikilink. MATH-WP08 converts those mentions after the notes exist.

---

## 4 | Finding → Work Package Map

| Finding (audit) | Severity | Closed by |
|---|---|---|
| F1 Lower-secondary algebra has no Fundamental home | 🔴 | MATH-WP01 (+ linear inequalities patch in 11 by MATH-WP05) |
| F2 Lower-secondary geometry thin or missing | 🔴 | MATH-WP02 (+ cross-sections and views patch in 12 by MATH-WP05) |
| F3 Money and time thin at primary | 🟡 | MATH-WP03 |
| F4 Interest and value of money, radicals, law of sines and cosines | 🟡 | MATH-WP03 (interest) + MATH-WP07 (radicals in 06, sines and cosines in 09) |
| F5 Dot plots, stem-and-leaf, box plots thin | 🟢 | MATH-WP06 |
| F6 Fundamental grade bands misplaced | 🔴 | MATH-WP04, 05, 06 |
| F7 Advance year labels misplaced | 🟡 | MATH-WP07 |
| F8 No note cites a standard code | 🟡 | every WP (each owner adds `standards:` and, for Advance notes, `outcomes:`) |
| F9 Baseline overviews, em-dashes, cheat-sheet Thai | 🟡 | MATH-WP08 |

---

## 5 | Definition of Done (global gates)

Every WP must pass all of these; the checker enforces G1–G6.

| Gate | Rule |
|---|---|
| **G1 Traceability** | Every owned note has `standards:` exactly equal to the list in its brief. Advance notes also have `outcomes:` and the target `course_codes:` (or `enrichment: true`). |
| **G2 Grade placement** | Fundamental notes: every assigned range (e.g. `ค1.1 ป.6/2-3`) appears in a section-1 table row **labelled with the same grade**; the checker fails a code found in another grade's row. Advance notes: every outcome range sits under the `### ม.X` heading of its own year; core indicators appear in section 1. |
| **G3 Content** | Every content rule in the brief matches (topic keywords with a minimum count). |
| **G4 Links** | Zero unresolved wikilinks in owned files; link only to notes that exist. |
| **G5 Formatting** | No em-dashes outside the H1; LaTeX with single backslashes; no CJK; no broken Thai (`ควำ`); no duplicated Thai vowels. |
| **G6 Frontmatter** | `tags`, `source`, `created` present; edited existing notes add `updated: 2026-MM-DD`. |
| **G7 Mermaid** | Every mermaid block parses (auditor verifies with the real mermaid parser). New blocks use `flowchart` with quoted labels. |
| **G8 Accuracy** | Mathematics is correct and every worked example recomputes; grade placement follows the official indicators, not memory or other countries' curricula; Thai terms match IPST textbook usage. Auditor reads every new note in full and spot-reads one note per edited WP. |

---

## 6 | Re-audit Protocol (what the auditor will run)

When every WP is 🟦 (or on request for a subset), the auditor:

1. Runs `math_check.py --all` (must exit 0) and `--coverage` (indicator-level coverage computed from frontmatter and section-1 placement, not keyword guesses).
2. Parses every mermaid block in `Mathematics/` with the real mermaid parser.
3. Reads every new note in full and at least one edited note per WP for G8, recomputing every worked example.
4. Re-runs the Thai QA scan and the vault-wide broken-link scan; checks `git diff --name-only` against each WP's Scope.
5. Writes `Audit/knowledge_audit_YYYYMMDD_math-standards-reaudit.md` with a closure table for F1–F9 and sets each WP to ✅ or ↩️ with Audit Notes in the WP file.

**Target after this plan:** 157/157 core indicators and 32/32 additional outcomes claimed by passing notes; F1–F9 closed.

---

## 7 | Files in This Folder

| File | Purpose |
|---|---|
| [[00_Mathematics_Improvement_Plan]] | This plan, tracker, rules |
| [[01_Mathematics_Authoring_Spec]] | Shared templates and formatting rules for every WP |
| `MATH-WP01_…` to `MATH-WP08_…` | One brief per work package |
| [[90_Mathematics_Official_Indicators_Reference]] | Full Thai text of all 157 indicators and 32 learning outcomes, with each one's home note |
| `tools/math_check.py` | Checker (standard-library Python 3) |
| `tools/math_baseline.json` | Data the checker reads: counts, home-note assignment, expected frontmatter, rules. Do not edit by hand |
| `tools/src/` | Generator: `assign.py` (home notes, WPs, audit marks), `rules.py` (content rules), `full.json` (official text), `build_plan.py`, `templates/`. Extraction chain used to build `full.json` from the PDF (needs PyMuPDF): `dump_blocks.py` → `thaifix.py` (decodes the book's legacy Thai font encoding) → `parse_math.py` → `make_full.py` (also validates that every indicator and outcome has exactly one home) |

---

## 8 | Change Log

| Date | Change | By |
|---|---|---|
| 2026-11-26 | Plan created from the 2026-11-26 audit (F1–F9); 8 WPs | Edu |
