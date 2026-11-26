"""Parse core indicators (ตัวชี้วัด) and additional outcomes (ผลการเรียนรู้เพิ่มเติม) from fixed.json.

Layout (PDF points): grade label x<115, indicator column 115<=x<296, '-' placeholder ~206,
content column x>=296. Core pages 14-38, additional pages 41-46.
"""
import json, sys, re
sys.stdout.reconfigure(encoding='utf-8')
P = json.load(open(sys.argv[1], encoding='utf-8'))
OUT = sys.argv[2]
TH = str.maketrans('๐๑๒๓๔๕๖๗๘๙', '0123456789')
NUM = re.compile(r'^([๑-๙][๐-๙]?)\.(?![๐-๙])\s*')
GRADE = re.compile(r'^([ปม])\.([๑-๖])')
STD = re.compile(r'มาตรฐาน ค ([๑-๓])\.([๑-๓])')
ADD_STRAND = re.compile(r'^สาระ(จำนวนและพีชคณิต|การวัดและเรขาคณิต|สถิติและความน่าจะเป็น|แคลคูลัส)\s*$')


CONTENT = {}  # (mode, std, grade) -> list of content lines (bold = topic heading)


def parse(pages, mode):
    items, cur = [], None
    std = grade = None
    group = {}  # additional mode: strand -> table counter
    for p in pages:
        ev = []
        for l in p['lines']:
            t = l['t'].strip()
            if not t or l['y'] > 680 or l['f'].startswith(('DB', 'Wp')):
                continue
            ev.append((l['y'], l['x'], t, l['f'], l['t'].endswith(' ')))
        ev.sort()
        for y, x, t, f, trail in ev:
            if mode == 'core':
                m = STD.search(t)
                if m and 'Bold' in f:
                    std = 'ค' + m.group(1).translate(TH) + '.' + m.group(2).translate(TH); grade = None; cur = None
                    continue
            else:
                m = ADD_STRAND.match(t)
                if m and 'Bold' in f:
                    group[m.group(1)] = group.get(m.group(1), 0) + 1
                    std = f'{m.group(1)} G{group[m.group(1)]}'; grade = None; cur = None
                    continue
            if x < 115:
                g = GRADE.match(t)
                if g:
                    ng = g.group(1) + '.' + g.group(2).translate(TH)
                    if ng != grade:
                        cur = None
                    grade = ng
                continue
            if x >= 296 and std and grade and t != '-' and not t.startswith('สาระการเรียนรู้'):
                lines = CONTENT.setdefault((mode, std, grade), [])
                if 'Bold' in f:
                    lines.append('## ' + t)
                elif t.startswith('-') or not lines:
                    lines.append(t.lstrip('- ').strip())
                else:
                    lines[-1] += t if lines[-1].endswith(('(', '-')) else ' ' + t
                continue
            if 115 <= x < 296 and std and grade:
                if t in ('-', 'ตัวชี้วัด', 'ผลการเรียนรู้', 'ชั้น'):
                    continue
                m = NUM.match(t)
                if m:
                    cur = {'std': std, 'grade': grade, 'n': int(m.group(1).translate(TH)),
                           'text': t[m.end():], 'page': p['page'], 'trail': trail}
                    items.append(cur)
                elif cur and cur['grade'] == grade and cur['std'] == std:
                    cur['text'] += (' ' if cur['trail'] else '') + t
                    cur['trail'] = trail
    for it in items:
        it['text'] = re.sub(r'\s+', ' ', it['text']).strip(); it.pop('trail', None)
    return items


core = parse([p for p in P if 14 <= p['page'] <= 38], 'core')
add = parse([p for p in P if 41 <= p['page'] <= 46], 'add')
content = {f'{m}|{s}|{g}': [re.sub(r'\s+', ' ', x).strip() for x in v] for (m, s, g), v in CONTENT.items()}
json.dump({'core': core, 'add': add, 'content': content}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# validation: numbering continuity per cell
from collections import OrderedDict, Counter
def check(items, label):
    cells = OrderedDict()
    for it in items:
        cells.setdefault((it['std'], it['grade']), []).append(it['n'])
    bad = {k: v for k, v in cells.items() if v != list(range(1, len(v) + 1))}
    print(f'{label}: {len(items)} items, {len(cells)} cells, numbering breaks: {bad}')
    return cells
cc = check(core, 'CORE'); ac = check(add, 'ADD')
G = ['ป.1', 'ป.2', 'ป.3', 'ป.4', 'ป.5', 'ป.6', 'ม.1', 'ม.2', 'ม.3', 'ม.4', 'ม.5', 'ม.6']
stds = sorted({k[0] for k in cc})
print('std  ' + ' '.join(f'{g:>4}' for g in G) + '  tot')
for s in stds:
    row = [len(cc.get((s, g), [])) for g in G]
    print(f'{s:5}' + ' '.join(f'{n:>4}' for n in row) + f'  {sum(row)}')
print('per grade', [sum(len(cc.get((s, g), [])) for s in stds) for g in G], 'total', len(core))
for k, v in ac.items(): print('ADD', k, len(v))
