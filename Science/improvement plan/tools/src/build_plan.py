"""Regenerate the science improvement plan from assign.py + rules.py + full.json.

    python "Science/improvement plan/tools/src/build_plan.py"            # baseline JSON + 90 reference only (safe)
    python "Science/improvement plan/tools/src/build_plan.py" --docs     # also 00, 01 and WP briefs, skipping WP files whose
                                                                  # Completion Report or Audit Notes have been filled in
    python "Science/improvement plan/tools/src/build_plan.py" --docs --force   # overwrite everything (loses reports!)

Edit assign.py (home-note assignment, WP ownership) or rules.py (content rules), then rerun.
full.json is the extracted text of the official OBEC/IPST 2560 indicator book; do not edit it.
"""
import json, sys, os, re, glob
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import assign as A
from rules import RULES

V = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..')).replace('\\', '/') + '/'
OUT = V + 'Science/improvement plan/'  # plan lives inside the subject folder
SRC = HERE + '/templates/'
DOCS = '--docs' in sys.argv
FORCE = '--force' in sys.argv
full = json.load(open(HERE + '/full.json', encoding='utf-8'))
GRADES = ['ป.1', 'ป.2', 'ป.3', 'ป.4', 'ป.5', 'ป.6', 'ม.1', 'ม.2', 'ม.3', 'ม.4', 'ม.5', 'ม.6']
STDS = ['ว1.1', 'ว1.2', 'ว1.3', 'ว2.1', 'ว2.2', 'ว2.3', 'ว3.1', 'ว3.2', 'ว4.1', 'ว4.2']


def clean(t):
    t = re.sub(r'\s*•.*$', '', t)          # bullet glued onto an indicator
    t = re.sub(r'([\u0e31\u0e34-\u0e3a\u0e47-\u0e4e])\1+', r'\1', t)
    t = t.replace('|', '\\|')
    return re.sub(r'\s+', ' ', t).strip()


# ---------- locate notes
paths = {}
for p in glob.glob(V + 'Science/**/*.md', recursive=True):
    if 'Cheat_Sheet' in p or 'improvement plan' in p: continue
    rel = os.path.relpath(p, V).replace('\\', '/')
    paths[os.path.basename(p)[:-3]] = rel
for b, d in A.NEW.items(): paths[b] = d + b + '.md'


def kind(name):
    p = paths[name]
    if '/Fundamental/' in p: return 'fundamental'
    if '/Computer Science/' in p: return 'cs'
    if '/Design and Technology/' in p: return 'dt'
    return 'advance'


def code(s, g, a, b):
    return f'{s} {g}/{a}' if a == b else f'{s} {g}/{a}-{b}'


def sort_key(c):
    s, rest = c.split(' ')
    g, r = rest.split('/')
    return (STDS.index(s), GRADES.index(g), int(r.split('-')[0]))


expect = {}
for name in paths:
    e = {'kind': kind(name), 'standards': []}
    expect[name] = e
for s, g, a, b, n in A.HOME:
    expect[n]['standards'].append(code(s, g, a, b))
for n, e in expect.items():
    e['standards'].sort(key=sort_key)
    if e['kind'] == 'advance':
        cells = [c for c, notes in A.OUT_HOME.items() if n in notes]
        e['outcomes'] = sorted(cells)
        if n in A.ENRICHMENT:
            e['enrichment'] = True
        else:
            years = sorted({c.split(' ')[1] for c in cells})
            subj = cells[0].split(' ')[0]
            e['years'] = years
            e['course_codes'] = ['ว3' + A.SUBJ_DIGIT[subj] + A.YEAR_DIGIT[y] for y in years]

# WP ownership
owned = {n for wp in A.WP for n in wp[5]}
wp12 = sorted([n for n, e in expect.items() if e['kind'] in ('advance', 'cs') and n not in owned and n not in A.NEW],
              key=lambda n: (paths[n].split('/')[2], n))
wps = {wp[0]: list(wp[5]) for wp in A.WP}
wps['SCI-WP12'] = wp12

counts = {s: {g: len(v['indicators']) for g, v in full['core'][s].items() if v['indicators']} for s in STDS}
baseline = {
    'generated': '2026-11-22', 'source': 'OBEC/IPST indicator book, science, revised B.E. 2560',
    'grades': GRADES, 'standards': STDS, 'counts': counts,
    'outcome_cells': sorted(A.OUT_HOME), 'new_notes': A.NEW, 'expect': expect, 'wps': wps,
    'rules': RULES,
}
os.makedirs(OUT + 'tools', exist_ok=True)
json.dump(baseline, open(OUT + 'tools/science_baseline.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ---------- renderers
def link(n):
    return f'`{n}` (new)' if n in A.NEW else f'[[{n}]]'


def ind_table(note):
    rows = []
    for s, g, a, b, n in A.HOME:
        if n != note: continue
        for i in range(a, b + 1):
            rows.append(f'| `{s} {g}/{i}` | {clean(full["core"][s][g]["indicators"][i - 1][1])} |')
    if not rows:
        return '_No core indicators are homed in this note._'
    rows.sort(key=lambda r: sort_key(r.split('`')[1]))
    return '| Code | Official indicator (ตัวชี้วัด) |\n|---|---|\n' + '\n'.join(rows)


def out_table(cell, rng=None):
    subj, g, gid = cell.split(' ')
    items = full['add'][f'{subj} {gid}'][g]['indicators']
    lo, hi = (1, len(items)) if not rng else map(int, rng.split('-'))
    rows = [f'| `{cell}/{n}` | {clean(t)} |' for n, t in items if lo <= n <= hi]
    return '| Code | Official learning outcome (ผลการเรียนรู้) |\n|---|---|\n' + '\n'.join(rows)


def content_callout(s, g):
    bullets = [clean(x).replace('\\|', '|') for x in full['core'][s][g]['content']]
    body = '\n'.join(f'> - {b}' for b in bullets)
    return f'> [!note]- Core content for {s} {g} (สาระการเรียนรู้แกนกลาง, {len(bullets)} points)\n{body}'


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
    rows = ['| Note | Folder | course_codes now | course_codes target | Years for "## 1" | outcomes | standards |', '|---|---|---|---|---|---|---|']
    for n in wp12:
        e = expect[n]
        folder = paths[n].split('/')[2]
        now = current_cc(n)
        tgt = '[' + ', '.join(e.get('course_codes', [])) + ']' if e.get('course_codes') else ('keep (enrichment)' if e.get('enrichment') else 'keep')
        flag = ' ⚠️' if e.get('course_codes') and now.replace(' ', '') != tgt.replace(' ', '') else ''
        yrs = ', '.join(e.get('years', [])) or '-'
        outs = ', '.join(e.get('outcomes', [])) or ('[] (enrichment)' if e.get('enrichment') else '-')
        std = ', '.join(e['standards']) or '[]'
        rows.append(f'| {link(n)} | {folder} | {now} | {tgt}{flag} | {yrs} | {outs} | {std} |')
    return '\n'.join(rows)


def fund_table(wpid):
    rows = ['| Note | Grades with indicators | Ranges section 1 must cite | Content rules |', '|---|---|---|---|']
    for n in wps[wpid]:
        e = expect[n]
        grades = sorted({c.split(' ')[1].split('/')[0] for c in e['standards']}, key=GRADES.index)
        rules = '; '.join(l for l, _, _ in RULES.get(n, [])) or 'none'
        rows.append(f'| {link(n)} | {", ".join(grades) or "none (cross-cutting)"} | {", ".join(e["standards"]) or "[]"} | {rules} |')
    return '\n'.join(rows)


def rules_list(note):
    r = RULES.get(note, [])
    if not r: return '_No content rules beyond the global gates._'
    return '\n'.join(f'- [ ] **{l}**: at least {k} match(es) of `{rx}`' for l, rx, k in r)


def tracker():
    rows = ['| WP | Title | Closes | Priority | Depends on | Owner | Status |', '|---|---|---|---|---|---|---|']
    for wid, title, fnd, pr, dep, notes, _ in A.WP:
        rows.append(f'| [[{wid}_{slug(wid)}\\|{wid}]] | {title} | {fnd} | {pr} | {dep or "none"} | | ⬜ Ready |')
    return '\n'.join(rows)


SLUGS = {'SCI-WP01': 'Computing_Science', 'SCI-WP02': 'Design_and_Technology', 'SCI-WP03': 'Physics_Elasticity_and_Fluids',
         'SCI-WP04': 'Chemistry_Lab_Skills', 'SCI-WP05': 'Celestial_Sphere_and_Timekeeping', 'SCI-WP06': 'Geologic_Resources_and_Maps',
         'SCI-WP07': 'Biology_Origin_and_Taxonomy', 'SCI-WP08': 'Realign_Life_Science', 'SCI-WP09': 'Realign_Chemistry',
         'SCI-WP10': 'Realign_Physics', 'SCI-WP11': 'Realign_Earth_and_Space', 'SCI-WP12': 'Advance_Metadata_and_Years',
         'SCI-WP13': 'Baseline_Sync'}


def slug(w): return SLUGS[w]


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
    out = []
    subj_names = {'ชีววิทยา': 'ชีววิทยา (Biology)', 'เคมี': 'เคมี (Chemistry)', 'ฟิสิกส์': 'ฟิสิกส์ (Physics)', 'โลก': 'โลก ดาราศาสตร์ และอวกาศ (Earth, Astronomy and Space)'}
    for subj in ['ชีววิทยา', 'เคมี', 'ฟิสิกส์', 'โลก']:
        out.append(f'\n### {subj_names[subj]}\n')
        for key in [k for k in full['add'] if k.startswith(subj + ' ')]:
            gid = key.split(' ')[1]
            for g in ['ม.4', 'ม.5', 'ม.6']:
                v = full['add'][key].get(g)
                if not v or not v['indicators']: continue
                cell = f'{subj} {g} {gid}'
                homes = ', '.join(link(n) for n in A.OUT_HOME[cell])
                out.append(f'\n#### `{cell}` ({len(v["indicators"])} outcomes): {homes}\n\n| Code | Learning outcome |\n|---|---|')
                for n, t in v['indicators']:
                    out.append(f'| `{cell}/{n}` | {clean(t)} |')
    return '\n'.join(out)


def render(text):
    text = text.replace('{{TRACKER}}', tracker()).replace('{{ADV_TABLE}}', adv_table())
    text = text.replace('{{REF_CORE}}', ref_core()).replace('{{REF_ADD}}', ref_add())
    text = re.sub(r'\{\{FUND_TABLE:([^}]+)\}\}', lambda m: fund_table(m.group(1)), text)
    text = re.sub(r'\{\{IND:([^}]+)\}\}', lambda m: ind_table(m.group(1)), text)
    text = re.sub(r'\{\{FM:([^}]+)\}\}', lambda m: fm_block(m.group(1)), text)
    text = re.sub(r'\{\{RULES:([^}]+)\}\}', lambda m: rules_list(m.group(1)), text)
    text = re.sub(r'\{\{OUT:([^}:]+)(?::([0-9-]+))?\}\}', lambda m: out_table(m.group(1), m.group(2)), text)
    text = re.sub(r'\{\{CONTENT:([^}:]+):([^}]+)\}\}', lambda m: content_callout(m.group(1), m.group(2)), text)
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


written, skipped = [], []
for src in sorted(glob.glob(SRC + '*.md.tpl')):
    name = os.path.basename(src)[:-4]
    if not DOCS and not name.startswith('90_'):
        continue
    if name.startswith('SCI-WP') and has_reports(OUT + name) and not FORCE:
        skipped.append(name)
        continue
    t = render(open(src, encoding='utf-8').read())
    open(OUT + name, 'w', encoding='utf-8', newline='\n').write(t)
    written.append((name, len(t.encode('utf-8'))))
for n, sz in written: print(f'{sz:>7}  {n}')
for n in skipped: print(f'skipped (has a filled report; use --force to overwrite): {n}')
print('baseline written: tools/science_baseline.json | WP12 notes:', len(wp12))
