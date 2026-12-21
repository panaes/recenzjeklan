import sys, os, re, json, glob
sys.path.insert(0, '/home/claude/k2')
from items2 import ITEMS

def paras(raw):
    out = []
    for block in re.split(r'\n\s*\n', raw):
        lines = [l.strip() for l in block.split('\n') if l.strip()]
        if not lines:
            continue
        t = ''
        for l in lines:
            if not t:
                t = l
            elif re.search(r'[a-ząęółśżźćń]-$', t) and re.match(r'[a-ząęółśżźćń]', l):
                t = t[:-1] + l
            elif t.endswith('-') and re.match(r'[a-ząęółśżźćń]', l) and re.search(r'\w-$', t):
                t = t[:-1] + l
            else:
                t += ' ' + l
        out.append(t)
    return out

def junk(p):
    letters = len(re.findall(r'[A-Za-zĄĘÓŁŚŻŹĆŃąęółśżźćń]', p))
    words = len(re.findall(r'[A-Za-zĄĘÓŁŚŻŹĆŃąęółśżźćń]{3,}', p))
    if re.match(r'^\S{1,12}:\s', p) and letters >= 4:
        return False
    return letters < 10 or words < 2 or letters / max(1, len(p)) < 0.55

from wordfreq import zipf_frequency as _z
import itertools
_cache = {}
def _lfix(w):
    if w in _cache: return _cache[w]
    pos = [i for i, ch in enumerate(w) if ch in 'lłLŁ']
    if not pos or len(pos) > 4 or len(w) < 3:
        _cache[w] = w; return w
    best, bf = w, _z(w.lower(), 'pl')
    of = bf
    for combo in itertools.product([0, 1], repeat=len(pos)):
        v = list(w)
        for k, i in enumerate(pos):
            ch = w[i]
            if combo[k]:
                v[i] = {'l': 'ł', 'ł': 'l', 'L': 'Ł', 'Ł': 'L'}[ch]
        v = ''.join(v)
        f = _z(v.lower(), 'pl')
        if f > bf: best, bf = v, f
    r = best if (bf >= of + 1.0 and bf >= 2.3) else w
    _cache[w] = r; return r

_MAP = {'l':'ł','ł':'l','t':'ł','J':'ł','e':'ę','ę':'e','a':'ą','ą':'a','o':'ó','ó':'o','z':'żź','ż':'z','s':'ś','ś':'s','c':'ć','ć':'c','n':'ń','ń':'n','L':'Ł','S':'Ś','Z':'ŻŹ'}
_c2 = {}
def _dfix(w):
    if w in _c2: return _c2[w]
    of = _z(w.lower(), 'pl')
    if of >= 1.5 or len(w) < 4 or not w[1:].islower():
        _c2[w] = w; return w
    pos = [i for i, ch in enumerate(w) if ch in _MAP and not (ch == 'J' and i > 0)]
    best, bf = w, of
    cands = []
    c1 = []
    for i in pos:
        if i == len(w) - 1 and w[i] in 'ąęa': continue
        for r in _MAP[w[i]]:
            c1.append(w[:i] + r + w[i+1:])
    for v in c1:
        f = _z(v.lower(), 'pl')
        if f > bf: best, bf = v, f
    if bf >= 3.0:
        _c2[w] = best; return best
    pos = [i for i in pos if not (i == len(w) - 1 and w[i] in 'ąęa')]
    for i, j in itertools.combinations(pos, 2):
        for r1 in _MAP[w[i]]:
            for r2 in _MAP[w[j]]:
                v = list(w); v[i] = r1; v[j] = r2; cands.append(''.join(v))
    for v in cands:
        f = _z(v.lower(), 'pl')
        if f > bf: best, bf = v, f
    r = best if bf >= 3.0 else w
    _c2[w] = r; return r

def lfix(p):
    return re.sub(r"[A-Za-zĄĘÓŁŚŻŹĆŃąęółśżźćń]+", lambda m: _dfix(_lfix(m.group(0))), p)

def fix(p):
    p = re.sub(r'^(?:KLA[MNP]|LAB|KLAMB)\S{0,3}\s+', 'KLAN: ', p)
    p = re.sub(r'\bB\.l\.G\b', 'B.I.G', p)
    p = re.sub(r'\bR\.l\.P\b', 'R.I.P', p)
    p = re.sub(r'\blce\b', 'Ice', p)
    p = re.sub(r'\blce-', 'Ice-', p)
    p = p.replace(' ,', ',')
    p = re.sub(r'\bIN([a-ząęółśżźćń])', r'N\1', p)
    p = re.sub(r'\bD\|', 'DJ', p)
    p = re.sub(r'\|(uices|ce\b|ce-|ce |eru|ay)', r'J\1', p).replace('Jce', 'Ice')
    p = p.replace('Notorlous', 'Notorious').replace('Bom Juices', 'Born Juices')
    p = re.sub(r'^(?:©|e|6|0|o|«|\*)\s+(?=[A-ZŁŚŻ„])', '• ', p)
    p = re.sub(r'\s*\[a$|\s*❑$|\s+[QO□]$', '', p)
    p = re.sub(r'(^|(?<=[.!?…] ))\|\s', 'I ', p)
    p = re.sub(r'\b[Bb]\.[1l|I]?\.?G\b|\bB\.\.G\b', 'B.I.G', p)
    p = re.sub(r'\bR\.[1l]\.P\b', 'R.I.P', p)
    p = p.replace('D]', 'DJ').replace(' lo Die', ' To Die')
    for a, b in [('zeby', 'żeby'), ('Zeby', 'Żeby'), ('kazd', 'każd'), ('Kazd', 'Każd'), ('oskarz', 'oskarż'),
                 ('wytwómi', 'wytwórni'), ('Wytwómi', 'Wytwórni'), ('wytwómia', 'wytwórnia')]:
        p = re.sub(r'\b' + a, b, p)
    p = re.sub(r'\bjuz\b', 'już', p); p = re.sub(r'\btez\b', 'też', p); p = re.sub(r'\bzycia?\b', lambda m: 'ż' + m.group(0)[1:], p)
    p = re.sub(r'\bzyci', 'życi', p)
    return p

def merge(ps):
    out = []
    for p in ps:
        if out and (re.match(r'[a-ząęółśżźćń]', p) or re.search(r'[a-ząęółśżźćń,]-?$', out[-1])) and not re.match(r'^(KLAN|[A-Z]{1,3}):', p):
            if out[-1].endswith('-') and re.match(r'[a-ząęółśżźćń]', p):
                out[-1] = out[-1][:-1] + p
            else:
                out[-1] += ' ' + p
        else:
            out.append(p)
    return out

res = []
for i, it in enumerate(ITEMS):
    ps = []
    for j in range(len(it['reg'])):
        raw = open(f'/home/claude/k2/crops_best/i{i:03d}_{j}.txt').read()
        ps += [lfix(fix(p)) for p in paras(raw) if not junk(p)]
    res.append(merge(ps))
os.makedirs('/home/claude/k2/txt', exist_ok=True)
for i, ps in enumerate(res):
    open(f'/home/claude/k2/txt/{i:03d}.txt', 'w').write('\n\n'.join(ps) + '\n')
print(sum(len(' '.join(p).split()) for p in res), 'words')
