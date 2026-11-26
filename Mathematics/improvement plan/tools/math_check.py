#!/usr/bin/env python3
"""Mathematics improvement plan checker (MATH-WP01..MATH-WP08).

Implementers run it before submitting a work package; the auditor runs it during the re-audit.
Data comes from math_baseline.json (generated from the official OBEC/IPST 2560 indicator book).

Usage (from the vault root or anywhere):
    python "Mathematics/improvement plan/tools/math_check.py" --wp MATH-WP01
    python "Mathematics/improvement plan/tools/math_check.py" --note 09_Ratios_and_Proportions
    python "Mathematics/improvement plan/tools/math_check.py" --all
    python "Mathematics/improvement plan/tools/math_check.py" --coverage

Exit code 0 = every checked item PASS (warnings allowed); 1 = at least one FAIL.
Standard library only. Python 3.8+.
"""
import argparse, glob, json, os, re, sys

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))  # tools -> improvement plan -> Mathematics -> vault
PLAN_DIR = 'Mathematics/improvement plan/'
BASE = json.load(open(os.path.join(HERE, 'math_baseline.json'), encoding='utf-8'))
GRADE_RX = r'[ปม]\.[1-6]'
DASHES = '\u2010\u2011\u2012\u2013\u2014\u2212'


def norm_code(s):
    s = s.strip().strip('"\'')
    s = re.sub(r'^ค\s+', 'ค', s)
    for d in DASHES:
        s = s.replace(d, '-')
    s = re.sub(r'\s*/\s*', '/', s)
    s = re.sub(r'\s*-\s*(?=\d)', '-', s)
    return re.sub(r'\s+', ' ', s)


def norm_text(t):
    t = re.sub(r'ค\s+(?=\d\.\d)', 'ค', t)
    for d in DASHES:
        t = t.replace(d, '-')
    return re.sub(r'(\d)\s*-\s*(\d)', r'\1-\2', t)


def code_grade(c):
    m = re.search(GRADE_RX, c)
    return m.group(0) if m else None


# ---------------------------------------------------------------- vault index
def index_vault():
    names, paths = {}, set()
    for p in glob.glob(os.path.join(VAULT, '**', '*.md'), recursive=True):
        rel = os.path.relpath(p, VAULT).replace('\\', '/')
        if rel.startswith('.git/') or '/.obsidian/' in rel:
            continue
        names.setdefault(os.path.basename(p)[:-3], []).append(rel)
        paths.add(rel[:-3])
    return names, paths


NAMES, PATHS = index_vault()


def note_path(name):
    """Resolve a mathematics note basename to an absolute path (or None)."""
    for rel in NAMES.get(name, []):
        if rel.startswith('Mathematics/') and not rel.startswith(PLAN_DIR) and '/Cheat_Sheet/' not in rel:
            return os.path.join(VAULT, rel)
    if name in BASE['new_notes']:
        return os.path.join(VAULT, BASE['new_notes'][name] + name + '.md')
    return None


# ---------------------------------------------------------------- parsing
def frontmatter(text):
    m = re.match(r'^---\r?\n(.*?)\r?\n---\r?\n', text, re.S)
    if not m:
        return None
    fm, key = {}, None
    for line in m.group(1).splitlines():
        if re.match(r'^\s+-\s+', line) and key:
            fm.setdefault(key, [])
            if isinstance(fm[key], list):
                fm[key].append(line.split('-', 1)[1].strip().strip('"\''))
            continue
        km = re.match(r'^([A-Za-z_][\w-]*):\s*(.*)$', line)
        if not km:
            continue
        key, val = km.group(1), km.group(2).strip()
        if val.startswith('['):
            inner = val.strip('[]').strip()
            fm[key] = [x.strip().strip('"\'') for x in re.findall(r'"[^"]*"|\'[^\']*\'|[^,]+', inner) if x.strip()] if inner else []
        elif val == '':
            fm[key] = []
        else:
            fm[key] = val.strip('"\'')
    return fm


def as_list(v):
    return v if isinstance(v, list) else ([v] if v else [])


def section(text, number):
    m = re.search(r'^## %d \|.*?$(.*?)(?=^## \d+ \||\Z)' % number, text, re.S | re.M)
    return m.group(1) if m else ''


def strip_code(text):
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    return re.sub(r'`[^`\n]*`', '', text)


def broken_links(text):
    bad = []
    for raw in re.findall(r'\[\[([^\]]+)\]\]', strip_code(text)):
        target = re.split(r'[|#]', raw.replace('\\', ''), 1)[0].strip()
        if not target:
            continue
        if target in NAMES or target.split('/')[-1] in NAMES or target in PATHS:
            continue
        bad.append(target)
    return bad


def hygiene(text):
    issues = []
    raw = re.sub(r'^---.*?---', '', text, count=1, flags=re.S)
    body = strip_code(raw)  # code spans and fenced blocks may quote bad examples on purpose
    h1_stripped = re.sub(r'^# .*$', '', body, flags=re.M)
    if '\u2014' in h1_stripped:
        issues.append(('FAIL', 'em-dash (—) found outside the H1: use a colon'))
    if re.search(r'\\\\[A-Za-z]', body):
        issues.append(('FAIL', 'double backslash before a LaTeX command (use \\frac, not \\\\frac)'))
    if re.search(r'[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]', body):
        issues.append(('FAIL', 'CJK characters found (Thai script only)'))
    if '\u0e04\u0e27\u0e33' in body:
        issues.append(('FAIL', 'broken Thai "ควำ" found: must be "ความ"'))
    if re.search(r'([\u0e31\u0e34-\u0e3a\u0e47-\u0e4e])\1', body):
        issues.append(('FAIL', 'duplicated Thai vowel or tone mark (e.g. ลััพ)'))
    if re.search(r'[\u0e01-\u0e2e][a-z]{2,}', body):
        issues.append(('WARN', 'Latin letters glued to Thai script (e.g. ควam)'))
    for block in re.findall(r'```mermaid\r?\n(.*?)```', raw, re.S):
        if re.match(r'\s*(%%.*\n\s*)*graph\s', block):
            issues.append(('WARN', 'mermaid uses "graph"; new blocks should use "flowchart"'))
    bl = broken_links(body)
    if bl:
        issues.append(('FAIL', 'unresolved wikilinks: ' + ', '.join(sorted(set(bl))[:8])))
    return issues


# ---------------------------------------------------------------- placement
def fundamental_rows(sec):
    """Return [(grade, normalized row text)] for table rows of section 1."""
    rows = []
    for line in sec.splitlines():
        m = re.match(r'^\|\s*\**\s*(' + GRADE_RX + r')', line)
        if m:
            rows.append((m.group(1), norm_text(line)))
    return rows


def advance_blocks(sec):
    """Return {grade: text} for '### ม.X' headings inside section 1, plus 'other' for the rest."""
    blocks, cur = {'other': ''}, 'other'
    for line in sec.splitlines():
        m = re.match(r'^###\s*(ม\.[4-6])', line)
        if m:
            cur = m.group(1); blocks.setdefault(cur, '')
            continue
        if re.match(r'^###\s', line):
            cur = 'other'
        blocks[cur] = blocks.get(cur, '') + norm_text(line) + '\n'
    return blocks


# ---------------------------------------------------------------- note checks
def check_note(name, results):
    exp = BASE['expect'].get(name, {})
    path = note_path(name)
    tag = name
    if not exp:
        results.append(('FAIL', tag, 'not a mathematics note known to the plan'))
        return
    if not path or not os.path.exists(path):
        results.append(('FAIL', tag, 'file missing: ' + (os.path.relpath(path, VAULT) if path else name)))
        return
    text = open(path, encoding='utf-8').read()
    fm = frontmatter(text)
    if fm is None:
        results.append(('FAIL', tag, 'no YAML frontmatter'))
        return
    for k in ('tags', 'source', 'created'):
        if k not in fm:
            results.append(('FAIL', tag, f'frontmatter missing "{k}"'))
    if name not in BASE['new_notes'] and 'updated' not in fm:
        results.append(('WARN', tag, 'existing note edited: add "updated: YYYY-MM-DD"'))
    sec1 = section(text, 1)
    # standards
    want_std = exp.get('standards', [])
    if 'standards' not in fm:
        results.append(('FAIL', tag, 'frontmatter missing "standards" (use [] if none)'))
    else:
        got = {norm_code(x) for x in as_list(fm['standards'])}
        if got != set(want_std):
            results.append(('FAIL', tag, f'standards mismatch: missing {sorted(set(want_std) - got)} unexpected {sorted(got - set(want_std))}'))
        else:
            results.append(('PASS', tag, f'standards = {len(want_std)} range(s)'))
    if exp['kind'] == 'fundamental':
        if not re.search(r'^## 1 \| Grade Band Breakdown', text, re.M):
            results.append(('FAIL', tag, 'missing "## 1 | Grade Band Breakdown"'))
        elif want_std:
            rows = fundamental_rows(sec1)
            missing, misplaced = [], []
            for c in want_std:
                hits = [g for g, line in rows if c in line]
                if not hits:
                    missing.append(c)
                elif any(g != code_grade(c) for g in hits):
                    misplaced.append(f'{c} in row {",".join(sorted(set(hits)))}')
            if missing:
                results.append(('FAIL', tag, f'section 1 table rows do not cite: {missing}'))
            if misplaced:
                results.append(('FAIL', tag, f'section 1 cites codes in the wrong grade row: {misplaced}'))
            if not missing and not misplaced:
                results.append(('PASS', tag, f'section 1 cites all {len(want_std)} range(s), each in its own grade row'))
    else:
        want_out = exp.get('outcomes', [])
        if 'outcomes' not in fm:
            results.append(('FAIL', tag, 'frontmatter missing "outcomes" (use [] if none)'))
        else:
            got = {norm_code(x) for x in as_list(fm['outcomes'])}
            if got != set(want_out):
                results.append(('FAIL', tag, f'outcomes mismatch: missing {sorted(set(want_out) - got)} unexpected {sorted(got - set(want_out))}'))
            else:
                results.append(('PASS', tag, f'outcomes = {len(want_out)} range(s)'))
        if exp.get('enrichment'):
            if fm.get('enrichment') not in ('true', 'True', True):
                results.append(('FAIL', tag, 'enrichment note: add "enrichment: true"'))
            else:
                results.append(('PASS', tag, 'enrichment: true'))
        else:
            cc = set(as_list(fm.get('course_codes', [])))
            if cc != set(exp['course_codes']):
                results.append(('FAIL', tag, f'course_codes {sorted(cc)} should be {exp["course_codes"]}'))
            else:
                results.append(('PASS', tag, f'course_codes = {exp["course_codes"]}'))
            blocks = advance_blocks(sec1)
            years = {k for k in blocks if k != 'other'}
            if years != set(exp['years']):
                results.append(('FAIL', tag, f'"## 1 | Course Coverage" year headings {sorted(years)} should be {exp["years"]}'))
            bad = [c for c in want_out if c not in blocks.get(code_grade(c) or '', '')]
            allsec = norm_text(sec1)
            bad += [c for c in want_std if c not in allsec]
            if bad:
                results.append(('FAIL', tag, f'section 1 does not cite (outcomes under their own year heading): {bad}'))
            elif want_out or want_std:
                results.append(('PASS', tag, 'section 1 cites every outcome under its year and every core indicator'))
    for label, rx, need in BASE['rules'].get(name, []):
        n = len(re.findall(rx, text, re.I | re.M))
        results.append(('PASS' if n >= need else 'FAIL', tag, f'content: {label} ({n}/{need})'))
    for lvl, msg in hygiene(text):
        results.append((lvl, tag, msg))


# ---------------------------------------------------------------- WP08 baseline checks
def check_baseline(results):
    bok = os.path.join(VAULT, 'body-of-knowledge', 'Mathematics')
    tag = 'BOK'
    ov = open(os.path.join(bok, 'Mathematics - Overview.md'), encoding='utf-8').read()
    for n in BASE['new_notes']:
        results.append(('PASS' if f'[[{n}' in ov else 'FAIL', tag, f'Mathematics - Overview maps {n}'))
    parents = {'00_Fundamental Mathematics - Overview.md': [n for n, d in BASE['new_notes'].items() if 'Fundamental' in d],
               '01_Advance Mathematics (Sci-Math) - Overview.md': [n for n, d in BASE['new_notes'].items() if 'Advance' in d]}
    for f, notes in parents.items():
        t = open(os.path.join(bok, f), encoding='utf-8').read()
        for n in notes:
            results.append(('PASS' if f'[[{n}' in t else 'FAIL', tag, f'{f[:-3]} lists {n}'))
        em = len(re.findall('\u2014', re.sub(r'^# .*$', '', t, flags=re.M)))
        results.append(('PASS' if not em else 'FAIL', tag, f'{f[:-3]}: em-dashes outside the H1 = {em}'))
    for p in glob.glob(os.path.join(bok, '**', '*.md'), recursive=True):
        bl = broken_links(open(p, encoding='utf-8').read())
        if bl:
            results.append(('FAIL', tag, f'{os.path.relpath(p, VAULT)}: unresolved {sorted(set(bl))}'))
    for p in glob.glob(os.path.join(VAULT, 'Mathematics', 'Cheat_Sheet', '*.md')):
        k = open(p, encoding='utf-8').read().count('\u0e04\u0e27\u0e33')
        if k:
            results.append(('FAIL', tag, f'{os.path.relpath(p, VAULT)}: {k} broken "ควำ"'))
    results.append(('PASS', tag, 'cheat sheets scanned for broken "ควำ"'))
    readme = open(os.path.join(VAULT, 'README.md'), encoding='utf-8').read()
    n_math = len([p for p in glob.glob(os.path.join(VAULT, 'Mathematics', '**', '*.md'), recursive=True)
                  if not os.path.relpath(p, VAULT).replace('\\', '/').startswith(PLAN_DIR)])
    m = re.search(r'\[Mathematics/\]\([^)]*\)\s*\|[^|]*\|\s*(\d+)', readme)
    results.append(('PASS' if m and int(m.group(1)) == n_math else 'FAIL', tag, f'README Mathematics count = {m.group(1) if m else "?"} (actual {n_math})'))
    n_bok = len(glob.glob(os.path.join(VAULT, 'body-of-knowledge', '**', '*.md'), recursive=True))
    m = re.search(r'\[body-of-knowledge/\]\([^)]*\)\s*\|[^|]*\|\s*(\d+)', readme)
    results.append(('PASS' if m and int(m.group(1)) == n_bok else 'FAIL', tag, f'README body-of-knowledge count = {m.group(1) if m else "?"} (actual {n_bok})'))


# ---------------------------------------------------------------- coverage
def expand(c):
    head, rng = c.rsplit('/', 1)
    a, b = (rng.split('-') + [rng])[:2]
    return [(head, i) for i in range(int(a), int(b) + 1)]


def coverage():
    core, outs = set(), set()
    for name, exp in BASE['expect'].items():
        res = []
        path = note_path(name)
        if not path or not os.path.exists(path):
            continue
        check_note(name, res)
        fails = [m for l, _, m in res if l == 'FAIL']
        if not any(('standards' in m or 'section 1' in m or 'Grade Band' in m or 'year headings' in m) for m in fails):
            for c in exp.get('standards', []):
                core.update(expand(c))
        if not any(('outcomes' in m or 'section 1' in m or 'year headings' in m or 'course_codes' in m) for m in fails):
            for c in exp.get('outcomes', []):
                outs.update(expand(c))
    grades = BASE['grades']
    print('| Standard | ' + ' | '.join(grades) + ' | Claimed |')
    print('|' + '---|' * (len(grades) + 2))
    tot = tot_c = 0
    for s in BASE['standards']:
        row, sc, sn = [], 0, 0
        for g in grades:
            n = BASE['counts'].get(s, {}).get(g, 0)
            if not n:
                row.append('·'); continue
            c = sum(1 for i in range(1, n + 1) if (f'{s} {g}', i) in core)
            sc += c; sn += n
            row.append(f'{c}/{n}' if c < n else f'✅ {n}')
        tot += sn; tot_c += sc
        print(f'| {s} | ' + ' | '.join(row) + f' | {sc}/{sn} |')
    n_out = sum(BASE['outcome_cells'].values())
    print(f'\nCore indicators claimed by a passing home note: {tot_c}/{tot} ({100 * tot_c / tot:.0f}%)')
    print(f'Additional outcomes claimed by a passing home note: {len(outs)}/{n_out}')
    missing = [f'{cell}/{i}' for cell, n in BASE['outcome_cells'].items() for i in range(1, n + 1) if (cell, i) not in outs]
    if missing:
        print('  unclaimed outcomes: ' + ', '.join(missing))


# ---------------------------------------------------------------- main
def report(results, title):
    fails = [r for r in results if r[0] == 'FAIL']
    warns = [r for r in results if r[0] == 'WARN']
    print(f'\n=== {title}: {"PASS" if not fails else "FAIL"} ({len(results) - len(fails) - len(warns)} pass, {len(warns)} warn, {len(fails)} fail)')
    for lvl, tag, msg in results:
        if lvl != 'PASS' or VERBOSE:
            print(f'  [{lvl}] {tag}: {msg}')
    return not fails


def main():
    global VERBOSE
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--wp'); ap.add_argument('--note'); ap.add_argument('--all', action='store_true')
    ap.add_argument('--coverage', action='store_true'); ap.add_argument('-v', '--verbose', action='store_true')
    a = ap.parse_args()
    VERBOSE = a.verbose
    if a.coverage:
        coverage(); return 0
    wps = BASE['wps']
    if a.note:
        targets = [(a.note, [a.note])]
    elif a.wp:
        if a.wp not in wps:
            print(f'unknown work package {a.wp}; known: {", ".join(wps)}'); return 1
        targets = [(a.wp, wps[a.wp])]
    elif a.all:
        targets = list(wps.items())
    else:
        ap.print_help(); return 0
    ok = True
    for title, notes in targets:
        res = []
        if title == 'MATH-WP08':
            check_baseline(res)
        for n in notes:
            check_note(n, res)
        ok = report(res, title) and ok
    return 0 if ok else 1


VERBOSE = False
if __name__ == '__main__':
    sys.exit(main())
