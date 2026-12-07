import sys
from template import apply, ok
tpls = [eval(l) for l in sys.argv[2:]]
N = int(sys.argv[1])
for tpl in tpls:
    cov = set((nn, qq) for nn in range(8, N+1) for qq in range(2, (nn+1)//2+1) if (lambda s: s is not None and ok(s, nn, qq))(apply(tpl, nn, qq)))
    print(tpl)
    for nn in range(8, N+1):
        print(f"{nn:3d} " + ''.join('#' if (nn, qq) in cov else '.' for qq in range(2, (nn+1)//2+1)))
