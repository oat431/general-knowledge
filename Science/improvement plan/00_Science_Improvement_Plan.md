---
type: improvement-plan
scope: "Science (ป.1–ม.6) against the official 2560 standards"
created: 2026-11-22
author: "Edu (Educator)"
source_audit: "Audit/knowledge_audit_20261122_science-standards.md"
baseline: "body-of-knowledge/Science/Science - Overview.md"
status: closed
tags: [improvement-plan, science, work-orders]
---

# Science Improvement Plan (2026-11-22)

> **What this is:** the work orders that close the findings of [[knowledge_audit_20261122_science-standards]]. Each work package (WP) is a self-contained brief an agent can pick up, implement, self-check, and hand back for audit.
> **Baseline:** [[Science - Overview]] (what the curriculum requires) · **Audit:** [[knowledge_audit_20261122_science-standards]] (how well the vault covers it) · **This folder:** what to build and how to prove it is done.

---

## 1 | Folder Responsibilities

| Folder | Job | Who edits it |
|---|---|---|
| `body-of-knowledge/` | Baseline facts: standards, indicators, which note maps to which cell | **Only SCI-WP13** during this plan |
| `Audit/` | Dated judgments: coverage marks, findings, re-audits | **Only the auditor (Edu)** |
| `Science/improvement plan/` | Work orders, shared spec, checker tool | Implementers edit only their WP's **Completion Report** and their tracker row |
| `Science/` (except `improvement plan/`) | The notes themselves | Implementers, limited to the files their WP owns |

---

## 2 | How to Work a Package

```mermaid
flowchart LR
    A["Pick a ⬜ Ready WP<br/>whose dependencies are met"] --> B["Set tracker row<br/>Owner + 🔄 In progress"]
    B --> C["Read the shared spec<br/>01_Science_Authoring_Spec"]
    C --> D["Build or edit<br/>owned files only"]
    D --> E["Run the checker<br/>--wp SCI-WPnn"]
    E -->|"FAIL"| D
    E -->|"PASS"| F["Fill the Completion Report<br/>set 🟦 Submitted"]
    F --> G["Auditor re-audits"]
    G -->|"rework"| D
    G -->|"accepted"| H["Auditor sets ✅ Audited"]
```

1. **Claim:** pick a ⬜ WP whose "Depends on" is satisfied. Write your agent name in **Owner** and set **🔄 In progress**. One agent per WP; one WP per agent at a time.
2. **Read:** [[01_Science_Authoring_Spec]] (templates, frontmatter, formatting, Thai QA) and your WP brief. Indicator text lives in the brief and in [[90_Science_Official_Indicators_Reference]]; you do not need the PDF.
3. **Build:** edit **only the files listed in your WP's Scope**. If you need a change elsewhere, write it under "Hand-offs" in your Completion Report.
4. **Self-check:** run the checker until it reports PASS:
   ```
   python "Science/improvement plan/tools/science_check.py" --wp SCI-WP01
   ```
5. **Submit:** fill the Completion Report at the bottom of your WP file (files touched, checker summary, hand-offs, open questions), then set **🟦 Submitted**.
6. **Never** set ✅ yourself, edit `Audit/`, or edit `body-of-knowledge/` (unless you own SCI-WP13).

### Status legend

| Mark | Meaning | Set by |
|---|---|---|
| ⬜ Ready | Not started; dependencies met or none | Plan |
| 🔄 In progress | Claimed; owner named | Implementer |
| ✅ Audited | Checker PASS + report filled; waiting for audit | Implementer |
| ↩️ Rework | Auditor found issues; see the WP's Audit Notes | Auditor |
| ✅ Audited | Accepted in a re-audit | **Auditor only** |
| ⛔ Blocked | Cannot proceed; reason in the report | Anyone |

---

## 3 | Tracker

| WP | Title | Closes | Priority | Depends on | Owner | Status |
|---|---|---|---|---|---|---|
| [[SCI-WP01_Computing_Science\|SCI-WP01]] | Computing Science for ป.1–ม.3 | F1, F2 | P1 | none | edu-agent/WP01 | ✅ Audited |
| [[SCI-WP02_Design_and_Technology\|SCI-WP02]] | Design and Technology (ม.1–ม.5) | F3, F4 | P1 | none | edu-agent/WP02 | ✅ Audited |
| [[SCI-WP03_Physics_Elasticity_and_Fluids\|SCI-WP03]] | Physics: Elasticity and Fluid Mechanics | F5 | P2 | none | edu-agent/WP03 | ✅ Audited |
| [[SCI-WP04_Chemistry_Lab_Skills\|SCI-WP04]] | Chemistry: Lab Skills, Safety and Problem Solving | F6 | P2 | none | edu-agent/WP04 | ✅ Audited |
| [[SCI-WP05_Celestial_Sphere_and_Timekeeping\|SCI-WP05]] | Earth: Celestial Sphere and Timekeeping | F7 | P2 | none | edu-agent/WP05 | ✅ Audited |
| [[SCI-WP06_Geologic_Resources_and_Maps\|SCI-WP06]] | Earth: Geologic Resources and Maps | F8 | P2 | none | edu-agent/WP06 | ✅ Audited |
| [[SCI-WP07_Biology_Origin_and_Taxonomy\|SCI-WP07]] | Biology: Origin of Life and Dichotomous Keys | F9, F15 (one note) | P3 | none | edu-agent/WP07 | ✅ Audited |
| [[SCI-WP08_Realign_Life_Science\|SCI-WP08]] | Fundamental realignment: Life Science (02–08) | F14, F10, F11 | P1 | none | edu-agent/WP08 | ✅ Audited |
| [[SCI-WP09_Realign_Chemistry\|SCI-WP09]] | Fundamental realignment: Chemistry (09–12) | F14, F10, F11 | P1 | none | edu-agent/WP09 | ✅ Audited |
| [[SCI-WP10_Realign_Physics\|SCI-WP10]] | Fundamental realignment: Physics (13–18) | F14, F10, F11 | P1 | none | edu-agent/WP10 | ✅ Audited |
| [[SCI-WP11_Realign_Earth_and_Space\|SCI-WP11]] | Fundamental realignment: Earth, Space and Process Skills (01, 19–21) | F14, F10, F11 | P1 | none | edu-agent/WP11 | ✅ Audited |
| [[SCI-WP12_Advance_Metadata_and_Years\|SCI-WP12]] | Advance metadata and year alignment | F15, F11, F12, F10 | P2 | SCI-WP03 to SCI-WP07 claimed first (file ownership) | edu-agent/WP12 | ✅ Audited |
| [[SCI-WP13_Baseline_Sync\|SCI-WP13]] | Baseline sync (body-of-knowledge) and README | F12, F13 | P3 | all other WPs 🟦 | edu-agent/WP13 | ✅ Audited |

### Dependency order

```mermaid
flowchart TD
    subgraph P1["Priority 1: start now, in parallel"]
        W1["SCI-WP01<br/>Computing ป.1–ม.3"]
        W2["SCI-WP02<br/>Design and Technology"]
        W8["SCI-WP08<br/>Realign Life Science"]
        W9["SCI-WP09<br/>Realign Chemistry"]
        W10["SCI-WP10<br/>Realign Physics"]
        W11["SCI-WP11<br/>Realign Earth and Space"]
    end
    subgraph P2["Priority 2 and 3: parallel"]
        W3["SCI-WP03<br/>Elasticity and Fluids"]
        W4["SCI-WP04<br/>Chemistry Lab Skills"]
        W5["SCI-WP05<br/>Celestial Sphere"]
        W6["SCI-WP06<br/>Geologic Resources"]
        W7["SCI-WP07<br/>Origin of Life, Keys"]
    end
    W12["SCI-WP12<br/>Advance metadata and years"]
    W13["SCI-WP13<br/>Baseline sync"]
    W3 --> W12
    W4 --> W12
    W5 --> W12
    W6 --> W12
    W7 --> W12
    W1 --> W13
    W2 --> W13
    W8 --> W13
    W9 --> W13
    W10 --> W13
    W11 --> W13
    W12 --> W13
```

SCI-WP12 only needs SCI-WP03 to SCI-WP07 to be **claimed** (so file ownership is settled), not finished. SCI-WP13 runs last because it writes the baseline links to every new note.

---

## 4 | Finding → Work Package Map

| Finding (audit) | Severity | Closed by |
|---|---|---|
| F1 ว4.2 Computing ป.1–ป.6 has no note | 🔴 | SCI-WP01 |
| F2 ว4.2 ม.1–ม.3 only covered at ม.4+ depth | 🟡 | SCI-WP01 |
| F3 ว4.1 ม.4–ม.5 has no note | 🔴 | SCI-WP02 |
| F4 ว4.1 ม.1–ม.3 thin | 🟡 | SCI-WP02 |
| F5 Physics fluids and elasticity | 🟡 | SCI-WP03 |
| F6 Chemistry lab practice and safety | 🟡 | SCI-WP04 |
| F7 Positional astronomy + star maps | 🟡 | SCI-WP05 (Advance) + SCI-WP11 (ว3.1 ป.5 star map) |
| F8 Topographic maps, petroleum | 🟡 | SCI-WP06 |
| F9 Origin of life, dichotomous keys | 🟡 | SCI-WP07 |
| F10 Thin Fundamental topics | 🟢 | SCI-WP08, 09, 10, 11 (+ weather symbols in SCI-WP12) |
| F11 No note cites a standard code | 🟡 | every WP (each owner adds `standards:` to its notes) |
| F12 Broken links | 🟡 | SCI-WP12 (content links) + SCI-WP13 (baseline links) |
| F13 Earth Science span mislabeled | 🟡 | SCI-WP13 |
| F14 Fundamental grade bands misplaced | 🔴 | SCI-WP08, 09, 10, 11 |
| F15 Advance year labels misplaced | 🟡 | SCI-WP12 (+ SCI-WP07 for 09_Diversity_of_Life) |

---

## 5 | Definition of Done (global gates)

Every WP must pass all of these; the checker enforces G1–G6.

| Gate | Rule |
|---|---|
| **G1 Traceability** | Every owned note has `standards:` exactly equal to the list in its brief (generated from the official home-note assignment). Advance notes also have `outcomes:` and the target `course_codes:`. |
| **G2 Grade placement** | Fundamental notes: "## 1 \| Grade Band Breakdown" cites every assigned indicator range (e.g. `ว2.3 ม.3/1-9`) in the grade row where it officially belongs. Advance notes: "## 1 \| Course Coverage" uses only the official year headings. |
| **G3 Content** | Every content rule in the brief matches (topic keywords with a minimum count). |
| **G4 Links** | Zero unresolved wikilinks in owned files; link only to notes that exist. |
| **G5 Formatting** | No em-dashes outside the H1; LaTeX with single backslashes; no CJK; no broken Thai (`ควำ`); no duplicated Thai vowels. |
| **G6 Frontmatter** | `tags`, `source`, `created` present; edited existing notes add `updated: 2026-MM-DD`. |
| **G7 Mermaid** | Every mermaid block parses (auditor verifies with the real mermaid parser). New blocks use `flowchart` with quoted labels. |
| **G8 Accuracy** | Science is correct; grade placement follows the official indicators, not memory or other countries' curricula; Thai terms match IPST textbook usage. Auditor spot-reads. |

---

## 6 | Re-audit Protocol (what the auditor will run)

When every WP is 🟦 (or on request for a subset), the auditor:

1. Runs `science_check.py --all` and `--coverage` (indicator-level coverage computed from frontmatter + section 1, not keyword guesses).
2. Parses every mermaid block in changed files with the real mermaid parser.
3. Spot-reads at least 1 note per WP for G8 accuracy, plus every new note in full.
4. Re-runs the Thai QA scan and vault-wide broken-link scan.
5. Writes `Audit/knowledge_audit_YYYYMMDD_science-standards-reaudit.md` with a closure table for F1–F15 and sets each WP to ✅ or ↩️ with Audit Notes in the WP file.

**Target after this plan:** 415/415 core indicators and 22/22 outcome cells claimed by passing notes; F1–F15 closed.

---

## 7 | Files in This Folder

| File | Purpose |
|---|---|
| [[00_Science_Improvement_Plan]] | This plan, tracker, rules |
| [[01_Science_Authoring_Spec]] | Shared templates and formatting rules for every WP |
| `SCI-WP01_…` to `SCI-WP13_…` | One brief per work package |
| [[90_Science_Official_Indicators_Reference]] | Full Thai text of all 415 indicators and 315 learning outcomes, with each one's home note |
| `tools/science_check.py` | Checker (standard-library Python 3) |
| `tools/science_baseline.json` | Data the checker reads: counts, home-note assignment, expected frontmatter, rules. Do not edit by hand |

---

## 8 | Change Log

| Date | Change | By |
|---|---|---|
| 2026-11-22 | Plan created from the 2026-11-22 audit (F1–F15); 13 WPs | Edu |
| 2026-11-25 | All 13 WPs submitted, checked and audited; F1–F15 closed; re-audit [[knowledge_audit_20261125_science-standards-reaudit]] | Edu |
