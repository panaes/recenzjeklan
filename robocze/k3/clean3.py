import sys, os, re
src = open('/home/claude/k2/clean2.py').read().split('res = []')[0].replace('from items2 import ITEMS', '')
exec(src)
sys.path.insert(0, '/home/claude/k3')
from items3 import A
os.makedirs('/home/claude/k3/txt', exist_ok=True)
for i, (pages, typ, tyt, kto, au, sk) in enumerate(A):
    ps = []
    if not sk:
        for p in pages:
            raw = open(f'/home/claude/k3/best/p{p:03d}.txt').read()
            ps += [lfix(fix(x)) for x in paras(raw) if not junk(x)]
        ps = merge(ps)
    open(f'/home/claude/k3/txt/{i:03d}.txt', 'w').write('\n\n'.join(ps) + '\n')
print(len(A))
