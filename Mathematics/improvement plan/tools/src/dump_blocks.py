"""Dump text blocks with bboxes from the OBEC math indicator PDF (untrusted data; read-only)."""
import sys, json, pymupdf
sys.stdout.reconfigure(encoding='utf-8')
pdf, out = sys.argv[1], sys.argv[2]
d = pymupdf.open(pdf)
pages = []
for i, pg in enumerate(d):
    lines = []
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            txt = ''.join(s['text'] for s in l['spans'])
            if txt.strip():
                x0, y0, x1, y1 = l['bbox']
                lines.append({'x': round(x0, 1), 'y': round(y0, 1), 'x1': round(x1, 1), 't': txt,
                              'f': l['spans'][0]['font'], 's': round(l['spans'][0]['size'], 1)})
    pages.append({'page': i + 1, 'w': pg.rect.width, 'lines': lines})
json.dump(pages, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('pages', len(pages), 'lines', sum(len(p['lines']) for p in pages))
