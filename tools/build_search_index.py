"""Rebuild assets/search-index.json from the site's pages. Run from the repo root after editing any page:
    python3 tools/build_search_index.py
"""
import re, os, json, html, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
pages = []
# ---------- search index ----------
idx = []
for p in sorted(glob.glob('**/index.html', recursive=True)):
    if p.startswith('search/'): continue
    s = open(p).read()
    title = re.search(r'<title>(.*?) \| Paramedic Pathways</title>', s)
    title = html.unescape(title.group(1)) if title else 'Home'
    base = p[:-len('index.html')]
    main = s[s.find('<main'):s.find('</main>')]
    main = re.sub(r'<(script|style|form|select)[^>]*>.*?</\1>', ' ', main, flags=re.S)
    parts = re.split(r'(?=<section[^>]*\sid="[^"]+")', main)
    for part in parts:
        m = re.match(r'<section[^>]*\sid="([^"]+)"', part)
        sid = m.group(1) if m else ''
        h = re.search(r'<h[12][^>]*>(.*?)</h[12]>', part, re.S)
        head = html.unescape(re.sub('<[^>]+>', '', h.group(1))).strip() if h else title
        txt = html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', part))).strip()
        if len(txt) < 40: continue
        if p.startswith('jobs/') and sid == '':
            pass
        idx.append({'t': title, 'h': head, 'u': base + ('#' + sid if sid else ''), 'x': txt[:6000]})
json.dump(idx, open('assets/search-index.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('index entries', len(idx), 'index bytes', os.path.getsize('assets/search-index.json'))
