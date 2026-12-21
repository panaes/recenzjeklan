import json, sys, re
sys.path.insert(0, '/home/claude/k3')
from items3 import A
P = '/home/claude/site/data.json'
d = json.load(open(P))
d['items'] = [i for i in d['items'] if i['nr'] != 3]
keep = {i['id'] for i in d['items']}; d['p'] = [p for p in d['p'] if p[0] in keep]
d['issues'] = [i for i in d['issues'] if i['nr'] != 3]
def mp(n): return {1: 'I okł.', 2: 'II okł.', 99: 'III okł.', 100: 'IV okł.'}.get(n, str(n - 2))
def rng(pages):
    a, b = mp(pages[0]), mp(pages[-1])
    return a if a == b else a + '–' + b
QPRE = re.compile(r'^(KLAN|Klan|K)\s*[:.]')
FULL = {}
try:
    sys.path.insert(0, '/home/claude/k3'); import corr3; FULL = corr3.FULL
except Exception as e:
    print('no corr3', e)
DONE = set(getattr(sys.modules.get('corr3'), 'DONE', set()))
nid = len(d['items'])
ALL = list(A) + [([p], 'Recenzja', 'Recenzje – str. %d' % (p - 2), 'Recenzje płyt', '', 0) for p in range(81, 92)]
ALL.sort(key=lambda a: a[0][0])
src_idx = {id(a): k for k, a in enumerate(A)}
for a in ALL:
    pages, typ, tyt, kto, au, sk = a
    k = src_idx.get(id(a))
    if k is not None:
        t = open(f'/home/claude/k3/txt/{k:03d}.txt').read()
    else:
        t = open(f'/home/claude/k3/best/p{pages[0]:03d}.txt').read()
        t = '\n\n'.join(x.strip().replace('\n', ' ') for x in re.split(r'\n\s*\n', t) if len(x.strip()) > 2)
    key = (pages[0], tyt)
    if k is not None and k in FULL: t = FULL[k]
    it = dict(id=nid, nr=3, typ=typ, tytul=tyt, kto=kto, autor=au, ocena=None, wytw='', str=rng(pages), dzial=kto, pdf=pages)
    if sk: it['skan'] = 1; it['extra'] = 1
    if not (k is not None and k in FULL): it['draft'] = 1
    if sk and not t.strip(): t = kto + '. Zobacz skan strony.'
    d['items'].append(it)
    for para in [x.strip() for x in t.split('\n\n') if x.strip()]:
        r = 'A'
        if para.startswith('### '): r, para = 'H', para[4:]
        elif para.startswith('S| '): r, para = 'S', para[3:]
        elif QPRE.match(para): r = 'Q'
        d['p'].append([nid, r, para])
    nid += 1
d['issues'].append(dict(nr=3, label='Nr 3/4 · 1998', cover='img/k03_p01.jpg', npages=100, prefix='img/k03_p',
    note='Numer podwójny. Wydawca: RRX Magazyn Klan. Red. naczelny: Arek Deliś. Cena 15 zł. Z płytą CD.',
    cd={'url': 'https://archive.org/details/various-klan-nr-34', 'img': 'https://archive.org/services/img/various-klan-nr-34'}))
assert all(i['id'] == k for k, i in enumerate(d['items']))
json.dump(d, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(d['items']), 'items')
