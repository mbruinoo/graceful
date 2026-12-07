"""Coverage of translation templates (from solver solutions in the cone 2.5q > n) over the cone."""
import sys
from template import template_of, apply, ok, parse
from slide import params
def incone(n, q):
    Q, e, r, p = params(q)
    return q >= 2 and 2*q - 1 <= n < p + r
N = int(sys.argv[1]); files = sys.argv[2:]
lines = [l for f in files for l in open(f) if l.strip() and 'NONE' not in l]
cone = [(n, q) for n in range(8, N+1) for q in range(2, (n+1)//2+1) if incone(n, q)]
seen = {}; allcov = set()
for line in lines:
    n, q, sig = parse(line)
    if not incone(n, q): continue
    tpl = template_of(sig, n, q)
    if tpl in seen: continue
    cov = set(c for c in cone if (lambda s: s is not None and ok(s, *c))(apply(tpl, *c)))
    seen[tpl] = cov; allcov |= cov
    print(n, q, tpl, len(cov), flush=True)
print("cone size", len(cone), "covered", len(allcov))
for n in range(8, N+1):
    row = [q for q in range(2, (n+1)//2+1) if incone(n, q)]
    print(f"{n:3d} " + ''.join('#' if (n, q) in allcov else '.' for q in row))
