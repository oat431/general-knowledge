"""Regenerate the mathematics improvement plan from assign.py + rules.py + full.json.

    python "Mathematics/improvement plan/tools/src/build_plan.py"            # baseline JSON + 90 reference only (safe)
    python "Mathematics/improvement plan/tools/src/build_plan.py" --docs     # also 00, 01 and WP briefs, skipping WP files whose
                                                                              # Completion Report or Audit Notes have been filled in
    python "Mathematics/improvement plan/tools/src/build_plan.py" --docs --force   # overwrite everything (loses reports!)

Edit assign.py (home-note assignment, WP ownership) or rules.py (content rules), then rerun.
full.json is the extracted text of the official OBEC/IPST 2560 mathematics indicator book; do not edit it.
"""
import json, sys, os, re, glob
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import assign as A
from rules import RULES

V = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..')).replace('\\', '/') + '/'
OUT = V + 'Mathematics/improvement plan/'  # plan lives inside the subject folder
SRC = HERE + '/templates/'
DOCS = '--docs' in sys.argv
FORCE = '--force' in sys.argv
full = json.load(open(HERE + '/full.json', encoding='utf-8'))
GRADES = ['ป.1', 'ป.2', 'ป.3', 'ป.4', 'ป.5', 'ป.6', 'ม.1', 'ม.2', 'ม.3', 'ม.4', 'ม.5', 'ม.6']
STDS = ['ค1.1', 'ค1.2', 'ค1.3', 'ค2.1', 'ค2.2', 'ค3.1', 'ค3.2']
STRANDS = ['พีชคณิต', 'เรขาคณิต', 'สถิติ', 'แคลคูลัส']


def clean(t):
    return re.sub(r'\s+', ' ', t.replace('|', '\\|')).strip()


# ---------- locate notes
paths = {}
for p in glob.glob(V + 'Mathematics/**/*.md', recursive=True):
    if 'Cheat_Sheet' in p or 'improvement plan' in p: continue
    paths[os.path.basename(p)[:-3]] = os.path.relpath(p, V).replace('\\', '/')
for b, d in A.NEW.items(): paths[b] = d + b + '.md'


def kind(name):
    return 'fundamental' if '/Fundamental/' in paths[name] else 'advance'


def code(s, g, a, b):
    return f'{s} {g}/{a}' if a == b else f'{s} {g}/{a}-{b}'


def core_key(c):
    s, rest = c.split(' ')
    g, r = rest.split('/')
    return (STDS.index(s), GRADES.index(g), int(r.split('-')[0]))


def out_key(c):
    sh, g, rest = c.split(' ')
    gid, r = rest.split('/')
    return (STRANDS.index(sh), GRADES.index(g), gid, int(r.split('-')[0]))


expect = {}
for name in paths:
    expect[name] = {'kind': kind(name), 'standards': [], 'outcomes': []}
for s, g, a, b, n in A.HOME:
    expect[n]['standards'].append(code(s, g, a, b))
for cell, a, b, n in A.OUT_HOME:
    expect[n]['outcomes'].append(f'{cell}/{a}' if a == b else f'{cell}/{a}-{b}')
for n, e in expect.items():
    e['standards'].sort(key=core_key)
    e['outcomes'].sort(key=out_key)
    if e['kind'] == 'advance':
        if n in A.ENRICHMENT:
            e['enrichment'] = True
            e['years'] = []
        else:
            src = e['outcomes'] or e['standards']
            yrs = sorted({c.split(' ')[1] if c in e['outcomes'] else c.split(' ')[1].split('/')[0] for c in src}, key=GRADES.index)
            e['years'] = yrs
            e['course_codes'] = [A.COURSE[y] for y in yrs]
    elif n in A.SUPPORT:
        e['support'] = A.SUPPORT[n]

# WP ownership
owned = {n for wp in A.WP for n in wp[5]}
wp07 = sorted([n for n, e in expect.items() if e['kind'] == 'advance' and n not in owned and n not in A.NEW])
wps = {wp[0]: list(wp[5]) for wp in A.WP}
wps['MATH-WP07'] = wp07
SLUGS = {wp[0]: wp[6] for wp in A.WP}

counts = {s: {g: len(v['indicators']) for g, v in full['core'][s].items() if v['indicators']} for s in STDS}
out_cells = {}
for key, gg in full['add'].items():
    sh, gid = key.split(' ')
    for g, v in gg.items():
        if v['indicators']:
            out_cells[f'{sh} {g} {gid}'] = len(v['indicators'])
baseline = {
    'generated': '2026-11-26', 'source': 'OBEC/IPST indicator book, mathematics, revised B.E. 2560',
    'grades': GRADES, 'standards': STDS, 'counts': counts, 'outcome_cells': out_cells,
    'new_notes': A.NEW, 'expect': expect, 'wps': wps, 'rules': RULES,
}
os.makedirs(OUT + 'tools', exist_ok=True)
json.dump(baseline, open(OUT + 'tools/math_baseline.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ---------- renderers
def link(n):
    return f'`{n}` (new)' if n in A.NEW else f'[[{n}]]'


def ind_table(note):
    rows = []
    for s, g, a, b, n in A.HOME:
        if n != note: continue
        for i in range(a, b + 1):
            rows.append((core_key(f'{s} {g}/{i}'), f'| `{s} {g}/{i}` | {clean(full["core"][s][g]["indicators"][i - 1][1])} |'))
    if not rows:
        return '_No core indicators are homed in this note._'
    return '| Code | Official indicator (ตัวชี้วัด) |\n|---|---|\n' + '\n'.join(r for _, r in sorted(rows))


def out_rows(note):
    rows = []
    for cell, a, b, n in A.OUT_HOME:
        if n != note: continue
        sh, g, gid = cell.split(' ')
        items = full['add'][f'{sh} {gid}'][g]['indicators']
        for k, t in items:
            if a <= k <= b:
                rows.append((out_key(f'{cell}/{k}'), f'| `{cell}/{k}` | {clean(t)} |'))
    if not rows:
        return '_No additional outcomes are homed in this note._'
    return '| Code | Official learning outcome (ผลการเรียนรู้เพิ่มเติม) |\n|---|---|\n' + '\n'.join(r for _, r in sorted(rows))


def content_callout(s, g):
    cell = full['core'][s][g]
    lines = []
    for x in cell['content']:
        lines.append(f'> **{clean(x[3:])}**' if x.startswith('## ') else f'> - {clean(x)}')
    return f'> [!note]- Core content for {s} {g} (สาระการเรียนรู้แกนกลาง)\n' + '\n'.join(lines)


def notes_content(note):
    cells = []
    for s, g, a, b, n in A.HOME:
        if n == note and (s, g) not in cells: cells.append((s, g))
    return '\n\n'.join(content_callout(s, g) for s, g in sorted(cells, key=lambda c: (STDS.index(c[0]), GRADES.index(c[1]))))


def wp_content(wid):
    cells = []
    for n in wps[wid]:
        for s, g, a, b, h in A.HOME:
            if h == n and (s, g) not in cells: cells.append((s, g))
    return '\n\n'.join(content_callout(s, g) for s, g in sorted(cells, key=lambda c: (STDS.index(c[0]), GRADES.index(c[1]))))


def fm_block(note):
    e = expect[note]
    lines = ['standards: [' + ', '.join(f'"{c}"' for c in e['standards']) + ']']
    if e['kind'] == 'advance':
        lines.append('outcomes: [' + ', '.join(f'"{c}"' for c in e['outcomes']) + ']')
        if e.get('course_codes'):
            lines.append('course_codes: [' + ', '.join(f'"{c}"' for c in e['course_codes']) + ']')
        if e.get('enrichment'):
            lines.append('enrichment: true')
    return '```yaml\n' + '\n'.join(lines) + '\n```'


def current_cc(note):
    p = V + paths[note]
    if not os.path.exists(p): return 'n/a'
    m = re.search(r'^course_codes:\s*(.*)$', open(p, encoding='utf-8').read(), re.M)
    return m.group(1).replace('"', '') if m else 'none'


def adv_table():
    rows = ['| Note | course_codes now | course_codes target | Year headings in "## 1" | standards | outcomes |', '|---|---|---|---|---|---|']
    for n in wp07:
        e = expect[n]
        now = current_cc(n)
        tgt = '[' + ', '.join(e['course_codes']) + ']' if e.get('course_codes') else 'keep (enrichment)'
        flag = ' ⚠️' if e.get('course_codes') and now.replace(' ', '') != tgt.replace(' ', '') else ''
        rows.append(f'| {link(n)} | {now} | {tgt}{flag} | {", ".join(e["years"]) or "keep"} | {", ".join(e["standards"]) or "[]"} | {", ".join(e["outcomes"]) or "[]"} |')
    return '\n'.join(rows)


def fund_table(wpid):
    rows = ['| Note | Grades with indicators | Ranges section 1 must cite | Content rules |', '|---|---|---|---|']
    for n in wps[wpid]:
        e = expect[n]
        grades = sorted({c.split(' ')[1].split('/')[0] for c in e['standards']}, key=GRADES.index)
        rules = '; '.join(l for l, _, _ in RULES.get(n, [])) or 'none'
        rows.append(f'| {link(n)} | {", ".join(grades) or "none (support note)"} | {", ".join(e["standards"]) or "[]"} | {rules} |')
    return '\n'.join(rows)


def rules_list(note):
    r = RULES.get(note, [])
    if not r: return '_No content rules beyond the global gates._'
    return '\n'.join(f'- [ ] **{l}**: at least {k} match(es) of `{rx}`' for l, rx, k in r)


def tracker():
    rows = ['| WP | Title | Closes | Priority | Depends on | Owner | Status |', '|---|---|---|---|---|---|---|']
    for wid, title, fnd, pr, dep, notes, slug in A.WP:
        rows.append(f'| [[{wid}_{slug}\\|{wid}]] | {title} | {fnd} | {pr} | {dep or "none"} | | ⬜ Ready |')
    return '\n'.join(rows)


def ref_core():
    out = []
    for s in STDS:
        out.append(f'\n### {s}\n')
        for g in GRADES:
            v = full['core'][s].get(g)
            if not v or not v['indicators']: continue
            out.append(f'\n#### {s} {g} ({len(v["indicators"])})\n\n| Code | Indicator | Home note |\n|---|---|---|')
            for n, t in v['indicators']:
                home = next(h for (ss, gg, a, b, h) in A.HOME if ss == s and gg == g and a <= n <= b)
                out.append(f'| `{s} {g}/{n}` | {clean(t)} | {link(home)} |')
    return '\n'.join(out)


def ref_add():
    names = {'พีชคณิต': 'สาระจำนวนและพีชคณิต (Number and Algebra)', 'เรขาคณิต': 'สาระการวัดและเรขาคณิต (Measurement and Geometry)',
             'สถิติ': 'สาระสถิติและความน่าจะเป็น (Statistics and Probability)', 'แคลคูลัส': 'สาระแคลคูลัส (Calculus)'}
    out = []
    for sh in STRANDS:
        out.append(f'\n### `{sh}`: {names[sh]}\n')
        for key in [k for k in full['add'] if k.startswith(sh + ' ')]:
            gid = key.split(' ')[1]
            for g in ['ม.4', 'ม.5', 'ม.6']:
                v = full['add'][key].get(g)
                if not v or not v['indicators']: continue
                cell = f'{sh} {g} {gid}'
                out.append(f'\n#### `{cell}` ({len(v["indicators"])})\n\n| Code | Learning outcome | Home note |\n|---|---|---|')
                for n, t in v['indicators']:
                    home = next(h for (c, a, b, h) in A.OUT_HOME if c == cell and a <= n <= b)
                    out.append(f'| `{cell}/{n}` | {clean(t)} | {link(home)} |')
    return '\n'.join(out)


def new_table():
    rows = ['| New note | Folder | Created by |', '|---|---|---|']
    for n, d in A.NEW.items():
        w = next(wp[0] for wp in A.WP if n in wp[5])
        rows.append(f'| `{n}` | `{d}` | {w} |')
    return '\n'.join(rows)


def render(text):
    text = text.replace('{{TRACKER}}', tracker()).replace('{{ADV_TABLE}}', adv_table()).replace('{{NEW_TABLE}}', new_table())
    text = text.replace('{{REF_CORE}}', ref_core()).replace('{{REF_ADD}}', ref_add())
    text = re.sub(r'\{\{FUND_TABLE:([^}]+)\}\}', lambda m: fund_table(m.group(1)), text)
    text = re.sub(r'\{\{IND:([^}]+)\}\}', lambda m: ind_table(m.group(1)), text)
    text = re.sub(r'\{\{OUT:([^}]+)\}\}', lambda m: out_rows(m.group(1)), text)
    text = re.sub(r'\{\{FM:([^}]+)\}\}', lambda m: fm_block(m.group(1)), text)
    text = re.sub(r'\{\{RULES:([^}]+)\}\}', lambda m: rules_list(m.group(1)), text)
    text = re.sub(r'\{\{CONTENT_WP:([^}]+)\}\}', lambda m: wp_content(m.group(1)), text)
    text = re.sub(r'\{\{CONTENT:([^}]+)\}\}', lambda m: notes_content(m.group(1)), text)
    text = re.sub(r'\{\{LINK:([^}]+)\}\}', lambda m: link(m.group(1)), text)
    assert '{{' not in text, re.findall(r'\{\{[^}]*\}\}', text)[:3]
    return text


PLACEHOLDERS = ('_(Implementer fills this in', '_(Auditor only.)_')


def has_reports(path):
    """True if a WP file's Completion Report or Audit Notes contain anything beyond the placeholders."""
    if not os.path.exists(path):
        return False
    t = open(path, encoding='utf-8').read()
    for head in ('Completion Report', 'Audit Notes'):
        m = re.search(r'^## \d+ \| ' + head + r'\s*$(.*?)(?=^## \d+ \||\Z)', t, re.S | re.M)
        if m:
            body = m.group(1).strip()
            if body and not any(body.startswith(p) for p in PLACEHOLDERS):
                return True
    return False


if __name__ == '__main__':
    written, skipped = [], []
    for src in sorted(glob.glob(SRC + '*.md.tpl')):
        name = os.path.basename(src)[:-4]
        if not DOCS and not name.startswith('90_'):
            continue
        if name.startswith('MATH-WP') and has_reports(OUT + name) and not FORCE:
            skipped.append(name)
            continue
        t = render(open(src, encoding='utf-8').read())
        open(OUT + name, 'w', encoding='utf-8', newline='\n').write(t)
        written.append((name, len(t.encode('utf-8'))))
    for n, sz in written: print(f'{sz:>7}  {n}')
    for n in skipped: print(f'skipped (has a filled report; use --force to overwrite): {n}')
    print('baseline written: tools/math_baseline.json | WP07 notes:', len(wp07))
