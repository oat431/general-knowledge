#!/usr/bin/env python3
"""Science improvement plan checker (SCI-WP01..SCI-WP13).

Implementers run it before submitting a work package; the auditor runs it during the re-audit.
Data comes from science_baseline.json (generated from the official OBEC/IPST 2560 indicator book).

Usage (from the vault root or anywhere):
    python "Science/improvement plan/tools/science_check.py" --wp SCI-WP01
    python "Science/improvement plan/tools/science_check.py" --note 16_Light
    python "Science/improvement plan/tools/science_check.py" --all
    python "Science/improvement plan/tools/science_check.py" --coverage

Exit code 0 = every checked item PASS (warnings allowed); 1 = at least one FAIL.
Standard library only. Python 3.8+.
"""
import argparse, glob, json, os, re, sys

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))  # tools -> improvement plan -> Science -> vault
PLAN_DIR = 'Science/improvement plan/'
BASE = json.load(open(os.path.join(HERE, 'science_baseline.json'), encoding='utf-8'))

DASHES = '\u2010\u2011\u2012\u2013\u2014\u2212'


def norm_code(s):
    s = s.strip().strip('"\'')
    s = re.sub(r'^ว\s+', 'ว', s)
    for d in DASHES:
        s = s.replace(d, '-')
    s = re.sub(r'\s*/\s*', '/', s)
    s = re.sub(r'\s+', ' ', s)
    return s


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
    """Resolve a science note basename to an absolute path (or None)."""
    for rel in NAMES.get(name, []):
        if rel.startswith('Science/') and not rel.startswith(PLAN_DIR):
            return os.path.join(VAULT, rel)
    if name in BASE['new_notes']:
        return os.path.join(VAULT, BASE['new_notes'][name] + name + '.md')
    rels = NAMES.get(name)
    return os.path.join(VAULT, rels[0]) if rels else None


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
        if re.match(r'\s*graph\s', block):
            issues.append(('WARN', 'mermaid uses "graph"; new blocks should use "flowchart"'))
    bl = broken_links(body)
    if bl:
        issues.append(('FAIL', 'unresolved wikilinks: ' + ', '.join(sorted(set(bl))[:8])))
    return issues


# ---------------------------------------------------------------- note checks
def expected(name):
    return BASE['expect'].get(name, {})


def check_note(name, results):
    exp = expected(name)
    path = note_path(name)
    tag = name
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
    # standards
    if 'standards' not in fm:
        results.append(('FAIL', tag, 'frontmatter missing "standards" (use [] if none)'))
    else:
        got = {norm_code(x) for x in (fm['standards'] if isinstance(fm['standards'], list) else [fm['standards']]) if x}
        want = set(exp.get('standards', []))
        if got != want:
            results.append(('FAIL', tag, f'standards mismatch: missing {sorted(want - got)} unexpected {sorted(got - want)}'))
        else:
            results.append(('PASS', tag, f'standards = {len(want)} range(s)'))
    # outcomes / course codes (Advance science subjects)
    if exp.get('kind') == 'advance':
        got = set(fm.get('outcomes', []) if isinstance(fm.get('outcomes', []), list) else [fm['outcomes']])
        want = set(exp.get('outcomes', []))
        if 'outcomes' not in fm:
            results.append(('FAIL', tag, 'frontmatter missing "outcomes" (use [] for enrichment notes)'))
        elif {norm_code(x) for x in got} != want:
            results.append(('FAIL', tag, f'outcomes mismatch: missing {sorted(want - got)} unexpected {sorted(got - want)}'))
        else:
            results.append(('PASS', tag, f'outcomes = {sorted(want) or "[] (enrichment)"}'))
        if exp.get('course_codes'):
            cc = set(fm.get('course_codes', []) if isinstance(fm.get('course_codes', []), list) else [fm['course_codes']])
            if cc != set(exp['course_codes']):
                results.append(('FAIL', tag, f'course_codes {sorted(cc)} should be {exp["course_codes"]}'))
            else:
                results.append(('PASS', tag, f'course_codes = {exp["course_codes"]}'))
            years = set(re.findall(r'^###\s*(ม\.[4-6])', section(text, 1), re.M))
            if years != set(exp['years']):
                results.append(('FAIL', tag, f'"## 1 | Course Coverage" year headings {sorted(years)} should be {exp["years"]}'))
        if exp.get('enrichment') and fm.get('enrichment') not in ('true', 'True', True):
            results.append(('FAIL', tag, 'enrichment note: add "enrichment: true"'))
    # grade-band section (Fundamental)
    if exp.get('kind') == 'fundamental' and exp.get('standards'):
        sec = norm_code(section(text, 1))
        missing = [c for c in exp['standards'] if c not in sec]
        if not re.search(r'^## 1 \| Grade Band Breakdown', text, re.M):
            results.append(('FAIL', tag, 'missing "## 1 | Grade Band Breakdown"'))
        elif missing:
            results.append(('FAIL', tag, f'section 1 does not cite indicator codes: {missing}'))
        else:
            results.append(('PASS', tag, f'section 1 cites all {len(exp["standards"])} indicator range(s)'))
    # content rules
    for label, rx, need in BASE['rules'].get(name, []):
        n = len(re.findall(rx, text, re.I | re.M))
        results.append(('PASS' if n >= need else 'FAIL', tag, f'content: {label} ({n}/{need})'))
    for lvl, msg in hygiene(text):
        results.append((lvl, tag, msg))


# ---------------------------------------------------------------- WP13 baseline checks
def check_baseline(results):
    bok = os.path.join(VAULT, 'body-of-knowledge', 'Science')
    tag = 'BOK'
    ov = open(os.path.join(bok, 'Science - Overview.md'), encoding='utf-8').read()
    for n in BASE['new_notes']:
        results.append(('PASS' if f'[[{n}' in ov else 'FAIL', tag, f'Science - Overview maps {n}'))
    dt = os.path.join(bok, '06_Design and Technology - Overview.md')
    results.append(('PASS' if os.path.exists(dt) else 'FAIL', tag, '06_Design and Technology - Overview exists'))
    parents = {'00_Fundamental Science - Overview.md': ['23_Algorithms_and_Programming', '24_Data_and_Information', '25_Digital_Safety_and_Media_Literacy'],
               '01_Physics - Overview.md': ['24_Elasticity_and_Fluid_Mechanics'], '02_Chemistry - Overview.md': ['21_Lab_Skills_Safety_and_Problem_Solving'],
               '04_Earth Science - Overview.md': ['11_Celestial_Sphere_and_Timekeeping', '12_Geologic_Resources_and_Maps']}
    for f, notes in parents.items():
        t = open(os.path.join(bok, f), encoding='utf-8').read()
        for n in notes:
            results.append(('PASS' if f'[[{n}' in t else 'FAIL', tag, f'{f[:-3]} lists {n}'))
    for p in glob.glob(os.path.join(bok, '**', '*.md'), recursive=True):
        bl = broken_links(open(p, encoding='utf-8').read())
        if bl:
            results.append(('FAIL', tag, f'{os.path.relpath(p, VAULT)}: unresolved {sorted(set(bl))}'))
    es = open(os.path.join(bok, '04_Earth Science - Overview.md'), encoding='utf-8').read()
    top = open(os.path.join(VAULT, 'body-of-knowledge', 'Body of Knowledge - Overview.md'), encoding='utf-8').read()
    results.append(('FAIL' if re.search(r'ม\.4\s*[-–]\s*ม\.5\)', es) else 'PASS', tag, 'Earth Science overview span is ม.4–ม.6'))
    results.append(('FAIL' if 'ว341 (elective)' in top + es else 'PASS', tag, 'no "ว341 (elective)" label left'))
    readme = open(os.path.join(VAULT, 'README.md'), encoding='utf-8').read()
    n_sci = len([p for p in glob.glob(os.path.join(VAULT, 'Science', '**', '*.md'), recursive=True)
                 if not os.path.relpath(p, VAULT).replace('\\', '/').startswith(PLAN_DIR)])  # notes only
    m = re.search(r'\[Science/\]\([^)]*\)\s*\|[^|]*\|\s*(\d+)', readme)
    results.append(('PASS' if m and int(m.group(1)) == n_sci else 'FAIL', tag, f'README Science count = {m.group(1) if m else "?"} (actual {n_sci})'))


# ---------------------------------------------------------------- coverage
def coverage():
    claimed, cells = set(), set()
    for name, exp in BASE['expect'].items():
        res = []
        path = note_path(name)
        if not path or not os.path.exists(path):
            continue
        check_note(name, res)
        ok_std = not any(l == 'FAIL' and ('standards' in m or 'section 1' in m or 'Grade Band' in m) for l, _, m in res)
        ok_out = not any(l == 'FAIL' and 'outcomes' in m for l, _, m in res)
        if ok_std:
            for code in exp.get('standards', []):
                s, rest = code.split(' ')
                g, rng = rest.split('/')
                a, b = (rng.split('-') + [rng])[:2]
                for i in range(int(a), int(b) + 1):
                    claimed.add((s, g, i))
        if ok_out:
            cells.update(exp.get('outcomes', []))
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
            c = sum(1 for i in range(1, n + 1) if (s, g, i) in claimed)
            sc += c; sn += n
            row.append(f'{c}/{n}' if c < n else f'✅ {n}')
        tot += sn; tot_c += sc
        print(f'| {s} | ' + ' | '.join(row) + f' | {sc}/{sn} |')
    print(f'\nCore indicators claimed by a passing home note: {tot_c}/{tot} ({100 * tot_c / tot:.0f}%)')
    print(f'Additional outcome cells claimed by passing notes: {len(cells)}/{len(BASE["outcome_cells"])}')
    missing = sorted(set(BASE['outcome_cells']) - cells)
    if missing:
        print('  unclaimed cells: ' + ', '.join(missing))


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
    ok = True
    if a.coverage:
        coverage(); return 0
    wps = BASE['wps']
    targets = []
    if a.note:
        targets = [(a.note, [a.note])]
    elif a.wp:
        targets = [(a.wp, wps[a.wp])]
    elif a.all:
        targets = list(wps.items())
    else:
        ap.print_help(); return 0
    for title, notes in targets:
        res = []
        if title == 'SCI-WP13':
            check_baseline(res)
        for n in notes:
            check_note(n, res)
        ok = report(res, title) and ok
    return 0 if ok else 1


VERBOSE = False
if __name__ == '__main__':
    sys.exit(main())
