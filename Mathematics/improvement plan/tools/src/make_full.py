"""Turn parsed.json into full.json (std -> grade -> indicators/content) and validate assign.py against it."""
import json, sys, os, re, glob
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import assign as A

D = json.load(open(sys.argv[1], encoding='utf-8'))
OUT = sys.argv[2]
TH = str.maketrans('๐๑๒๓๔๕๖๗๘๙', '0123456789')
G = ['ป.1', 'ป.2', 'ป.3', 'ป.4', 'ป.5', 'ป.6', 'ม.1', 'ม.2', 'ม.3', 'ม.4', 'ม.5', 'ม.6']


def tidy(t):
    t = re.sub(r'([๐-๙])(?=[ก-ฮเแโใไ])', r'\1 ', t)      # "๑๐๐และ" -> "๑๐๐ และ"
    t = re.sub(r'(?<=[ก-ฮะ-ฺ็-๎])(?=[๐-๙])', ' ', t)    # "ไม่เกิน๑" -> "ไม่เกิน ๑"
    t = re.sub(r'(?<=[a-zA-Z])(?=[ก-ฮ])|(?<=[ก-ฮ])(?=[a-zA-Z])', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


full = {'core': {}, 'add': {}}
for it in D['core']:
    g = it['grade'].translate(TH)
    cell = full['core'].setdefault(it['std'], {}).setdefault(g, {'indicators': [], 'content': []})
    cell['indicators'].append([it['n'], tidy(it['text'])])
for it in D['add']:
    strand, gid = it['std'].rsplit(' ', 1)
    key = f'{A.STRAND[strand]} {gid}'
    g = it['grade'].translate(TH)
    cell = full['add'].setdefault(key, {}).setdefault(g, {'indicators': [], 'content': []})
    cell['indicators'].append([it['n'], tidy(it['text'])])
for k, lines in D['content'].items():
    mode, std, grade = k.split('|')
    g = grade.translate(TH)
    if mode == 'core':
        full['core'].setdefault(std, {}).setdefault(g, {'indicators': [], 'content': []})['content'] = [tidy(x) for x in lines]
    else:
        strand, gid = std.rsplit(' ', 1)
        full['add'].setdefault(f'{A.STRAND[strand]} {gid}', {}).setdefault(g, {'indicators': [], 'content': []})['content'] = [tidy(x) for x in lines]
json.dump(full, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------- validation of assign.py
errors = []
claimed = {}
for s, g, a, b, n in A.HOME:
    for i in range(a, b + 1):
        if (s, g, i) in claimed: errors.append(f'multi-claimed {s} {g}/{i}: {claimed[(s, g, i)]} and {n}')
        claimed[(s, g, i)] = n
allind = {(s, g, n) for s, gg in full['core'].items() for g, v in gg.items() for n, _ in v['indicators']}
miss = sorted(allind - set(claimed)); extra = sorted(set(claimed) - allind)
oc = {}
for cell, a, b, n in A.OUT_HOME:
    for i in range(a, b + 1):
        if (cell, i) in oc: errors.append(f'multi-claimed outcome {cell}/{i}')
        oc[(cell, i)] = n
allout = set()
for key, gg in full['add'].items():
    sh, gid = key.split(' ')
    for g, v in gg.items():
        for n, _ in v['indicators']:
            allout.add((f'{sh} {g} {gid}', n))
omiss = sorted(allout - set(oc)); oextra = sorted(set(oc) - allout)
# notes exist?
V = os.path.expanduser('~/knowledge_base/general-knowledge/')
existing = {os.path.basename(p)[:-3]: p for p in glob.glob(V + 'Mathematics/**/*.md', recursive=True) if 'Cheat_Sheet' not in p and 'improvement plan' not in p}
homes = set(claimed.values()) | set(oc.values())
unknown = sorted(h for h in homes if h not in existing and h not in A.NEW)
newexists = sorted(n for n in A.NEW if n in existing)
noind = sorted(n for n in existing if n not in homes and n not in A.ENRICHMENT and n not in A.SUPPORT)
# WP ownership
own = {}
for w in A.WP:
    for n in w[5]:
        if n in own: errors.append(f'{n} owned by {own[n]} and {w[0]}')
        own[n] = w[0]
fund_unowned = sorted(n for n, p in existing.items() if '/Fundamental/' in p.replace('\\', '/') and n not in own)
# vault-wide basename collisions for new notes
allnames = {}
for p in glob.glob(V + '**/*.md', recursive=True):
    allnames.setdefault(os.path.basename(p)[:-3], []).append(p)
coll = {n: allnames[n] for n in A.NEW if n in allnames}
print('core indicators:', len(allind), 'claimed:', len(claimed), 'missing:', miss[:5], 'extra:', extra[:5])
print('outcomes:', len(allout), 'claimed:', len(oc), 'missing:', omiss[:5], 'extra:', oextra[:5])
print('unknown homes:', unknown, '| new already exist:', newexists, '| name collisions:', coll)
print('existing notes with no home and not enrichment/support:', noind)
print('Fundamental notes not owned by a WP:', fund_unowned)
print('marks keys valid:', all(k in allind for k in A.MARKS), all(k in oc for k in A.OUT_MARKS))
print('errors:', errors)
