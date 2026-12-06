import sys, hook
def tmpl(k, a, e, b, c2):
    return [(k+1, k+a, 2*k), (k+a+1+e, 2*k-3, c2), (2*k+3+b, 3*k-1, 6*k+3), (3*k, 3*k, 6*k+1)]
for k in map(int, sys.argv[1:]):
    res = []
    for a in range(1, k-3):
        for e in range(0, 4):
            for b in range(0, 9):
                for dc in (0, 2, 4):
                    lo = hook.leftover(k, tmpl(k, a, e, b, 2*k-2-dc))
                    if lo is None: continue
                    s = hook.solve(*lo[:3], cap=20000)
                    if s: res.append((a, e, b, dc))
    print(k, len(res)); print(' ', [(a-k//2, a-k, e, b, dc) for a, e, b, dc in res], flush=True)
