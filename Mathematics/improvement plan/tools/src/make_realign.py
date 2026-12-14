"""Write the three Fundamental realignment WP templates (MATH-WP04..06)."""
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
SRC = os.path.expanduser('~/knowledge_base/general-knowledge/Mathematics/improvement plan/tools/src/')
sys.path.insert(0, SRC)
import assign as A

PATCH = {
    '11_Basic_Algebra': 'Add a section **Linear Inequalities in One Variable (ม.3)**: properties of inequality (สมบัติของการไม่เท่ากัน), flipping the sign when multiplying by a negative, solving, showing solutions on a number line, and word problems (`ค1.3 ม.3/1`). Move any inequality content now shown at ม.2 to ม.3. Quadratic equations and systems now have their own notes (`23_Quadratic_Equations_and_Functions`, `24_Systems_of_Linear_Equations`): shorten those parts to a summary that points there.',
    '12_Geometry_Shapes': 'Add a section **2D and 3D Relationships (ม.1)**: cross-sections (หน้าตัด) of prisms, cylinders, cones and spheres, and front, side and top views (ภาพด้านหน้า ด้านข้าง ด้านบน) of solids built from cubes (`ค2.2 ม.1/2`). Keep parallel lines, congruence and Pythagoras, now in the ม.2 row. Constructions with compass and straightedge, transformations, similarity and circles now have their own notes (26–29): point there.',
    '13_Measurement': 'Telling time, duration and money problems now live in `25_Time_and_Money`: keep a short summary and point there.',
    '18_Statistics_Data_Handling': 'Add **dot plots, stem-and-leaf plots and histograms with measures of centre (ม.2)** and **box plots with quartiles (ม.3)** (`ค3.1 ม.2/1`, `ค3.1 ม.3/1`), each with a small worked data set. Correct the primary rows: pictographs ป.1–ป.3, one-way tables ป.3, bar graphs and two-way tables ป.4 (read) and ป.5 (draw), line graphs ป.5, pie charts ป.6.',
    '19_Probability': 'Section 1 must show **ม.3 only** (`ค3.2 ม.3/1`: random experiments and the probability of an event). Chance vocabulary and simple experiments now shown at ป.4–ม.2 stay as "(enrichment)". Conditional probability is not in the core: label it enrichment and point to [[17_Probability]] (ม.4–ม.5).',
    '17_Sets': 'Sets have **no Fundamental indicator**: the official start is ม.4 (`ค1.1 ม.4/1`, home [[01_Sets_and_Logic]]). Rebuild section 1 so every band says so, and present the note as an early-start enrichment note for curious ม.1–ม.3 students.',
    '04_Integers': 'This is a **support note**: integers are the first half of `ค1.1 ม.1/1` (home [[07_Rational_Numbers]]). Section 1: primary bands carry the "_No indicators…_" line (negative numbers are not taught before ม.1); the ม.1 row describes integers and links [[07_Rational_Numbers]] for the code. Keep `standards: []`.',
    '20_Mathematical_Processes': 'This is a **support note** for the five mathematical skills and processes (ทักษะและกระบวนการทางคณิตศาสตร์: problem solving, communication, connections, reasoning, creative thinking), which have no indicators. Keep `standards: []`; make section 1 a grade-band summary that does not contradict other notes, and name the five official skills with their Thai names.',
    '09_Ratios_and_Proportions': 'Move ratio introduction from ป.5 to **ป.6** (`ค1.1 ป.6/2-3`, `ค1.1 ป.6/11`); the ป.5 row is the unitary method, บัญญัติไตรยางศ์ (`ค1.1 ป.5/2`); ม.1 is ratio, proportion and percent applications (`ค1.1 ม.1/3`). No indicators at ม.2–ม.3: mark that content enrichment.',
    '03_Factors_Multiples_and_Number_Theory': 'Factors, primes, prime factorization, GCD (ห.ร.ม.) and LCM (ค.ร.น.) are all **ป.6** (`ค1.1 ป.6/4-6`). Earlier and later rows become background or enrichment.',
    '07_Rational_Numbers': 'ม.1 = integers and rational numbers (`ค1.1 ม.1/1`); ม.2 = real numbers, square roots and cube roots, irrational numbers (`ค1.1 ม.2/2`). Exponents now live in `21_Exponents_and_Scientific_Notation`.',
    '01_Numbers_and_Numeration': 'Number ranges by grade: ป.1 to 100, ป.2 to 1,000, ป.3 to 100,000, ป.4 above 100,000. ป.5–ป.6 have no numeration indicators. Scientific notation moves to `21_Exponents_and_Scientific_Notation`.',
    '14_Area_and_Perimeter': 'Area starts at **ป.4** with rectangles (`ค2.1 ป.4/3`); ป.5 parallelograms and rhombuses (`ค2.1 ป.5/4`); ป.6 polygons and circles (`ค2.1 ป.6/2-3`). No indicators at ม.1–ม.3: label sectors and later material enrichment.',
    '15_Volume_and_Surface_Area': 'ป.5 rectangular prisms (`ค2.1 ป.5/3`), ป.6 solids made of rectangular prisms (`ค2.1 ป.6/1`), **ม.2** prisms and cylinders (`ค2.1 ม.2/1-2`), **ม.3** pyramids, cones and spheres (`ค2.1 ม.3/1-2`).',
}
INTRO = {
    'MATH-WP04': 'the nine number and operations notes (01–09)',
    'MATH-WP05': 'the seven algebra, geometry and measurement notes (10–16)',
    'MATH-WP06': 'the four data, chance and process notes (17–20)',
}
for wid, title, fnd, pr, dep, notes, slug in A.WP:
    if wid not in INTRO: continue
    patches = [n for n in notes if n in PATCH]
    parts = [f'''---
type: work-package
id: {wid}
title: "{title}"
status: ready
priority: {pr}
closes: [{fnd.replace(' ', '')}]
depends: none
owner: ""
created: 2026-11-26
tags: [improvement-plan, mathematics, work-package]
---

# {wid}: {title}

> **Goal:** put every topic in {INTRO[wid]} into the grade where the official 2560 indicators place it, cite the indicator codes, and patch the thin topics.
> **Closes:** F6 🔴 (grade placement) for these notes, F8 (traceability){", F5 (data displays)" if wid == "MATH-WP06" else ""}{", part of F1 and F2 (patches in 11 and 12)" if wid == "MATH-WP05" else ""} · **Priority:** {pr} · **Depends on:** none · **Size:** {len(notes)} note edits
> **Read first:** [[01_Mathematics_Authoring_Spec]] §2 (section 1 rules) · [[00_Mathematics_Improvement_Plan]] · audit §8.1 in [[knowledge_audit_20261126_math-standards]]

---

## 1 | Why

The audit found at least 10 of the 20 Fundamental notes placing a topic in a grade the official indicators contradict (F6): sets at ม.1 instead of ม.4, probability from ป.4 instead of ม.3, negative numbers at ป.5 instead of ม.1. A parent following the note would talk about the wrong topic for the child's year. Rebuilding section 1 from the official indicators fixes this and makes every note traceable.

## 2 | Scope (files you own)

{{{{FUND_TABLE:{wid}}}}}

All are existing notes: **edit, do not recreate**. Keep sections 2 onward unless a grade mention there is now wrong or the note's guidance below says otherwise.

## 3 | Method (per note)

1. Read the note's indicator table and the core-content callouts below (official Thai text).
2. Rewrite **"## 1 | Grade Band Breakdown"** in the new format ([[01_Mathematics_Authoring_Spec]] §2): one row per grade that has indicators, with the code range in the **Indicators** column and the row's first cell set to that grade (`| **ป.6** |`). Scope and Key Skills come from what the indicators ask for. Bands with no indicators get the one-line "_No indicators…_" note.
3. Search sections 3+ for grade mentions (`ป.`, `ม.`) and fix any that contradict the table.
4. Content the indicators do **not** ask for may stay in sections 3+, labelled "(enrichment)"; it must not appear as a grade row in section 1.
5. Add the frontmatter fields (`standards`, `updated`); fix `course_codes` to the grades that now have indicators (ค111–ค116 = ป.1–ป.6, ค211–ค213 = ม.1–ม.3; keep the existing value for support notes).
6. Apply the note-specific guidance and content rules.
7. Run `python "Mathematics/improvement plan/tools/math_check.py" --wp {wid}`.

---
''']
    for i, n in enumerate(notes, 4):
        parts.append(f'''## {i} | [[{n}]]

{{{{FM:{n}}}}}

{{{{IND:{n}}}}}
''')
        if n in A.SUPPORT and n not in PATCH:
            parts.append(f'**Support note:** {A.SUPPORT[n]}\n')
        if n in PATCH:
            parts.append(f'**Guidance:** {PATCH[n]}\n')
        parts.append(f'''**Content rules:**

{{{{RULES:{n}}}}}

---
''')
    k = len(notes) + 5
    parts.append(f'''## {k - 1} | Official Core Content for These Notes

The official core-content lists (สาระการเรียนรู้แกนกลาง) for every grade cell homed in this WP, once each. A cell's list covers the whole standard at that grade, so it may include topics owned by other notes.

{{{{CONTENT_WP:{wid}}}}}

---

## {k} | Acceptance Criteria

- [ ] `python "Mathematics/improvement plan/tools/math_check.py" --wp {wid}` → PASS (the checker fails any code placed in another grade's row)
- [ ] Global gates G1–G8 met; the auditor spot-checks every note's section 1 against the indicator tables above
- [ ] No content deleted except wrong grade claims; enrichment kept and labelled

## {k + 1} | Hand-offs Expected

- none for the baseline (MATH-WP08 updates the map after the new notes exist); list any cross-links you want added to notes you do not own

---

## {k + 2} | Completion Report

_(Implementer fills this in. Format: [[01_Mathematics_Authoring_Spec]] §8.)_

## {k + 3} | Audit Notes

_(Auditor only.)_
''')
    open(SRC + f'templates/{wid}_{slug}.md.tpl', 'w', encoding='utf-8').write('\n'.join(parts))
    print('wrote', wid, len(notes), 'notes; guidance for', patches)
