import sys
from template import template_of, apply, ok, parse
lines = [l for f in sys.argv[2:] for l in open(f) if l.strip()]
N = int(sys.argv[1])
seen = {}
for line in lines:
    n, q, sig = parse(line)
    if q < 5: continue
    assert ok(sig, n, q), line
    tpl = template_of(sig, n, q)
    if tpl in seen: continue
    cov = [(nn, qq) for nn in range(8, N+1) for qq in range(2, (nn+1)//2+1) if (lambda s: s is not None and ok(s, nn, qq))(apply(tpl, nn, qq))]
    seen[tpl] = cov
    print(n, q, tpl, len(cov), cov[:6], flush=True)
