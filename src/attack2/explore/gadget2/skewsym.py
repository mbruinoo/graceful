# Skew shapes whose column heights + row widths = target multiset T (all >= 1).
import sys
from collections import Counter
def shapes(T, limit=5):
    T = Counter(T); tot = sum(v * m for v, m in T.items())
    if tot % 2: return []
    cells = tot // 2; n = sum(T.values()); out = []
    def widths(bs, cs, beta):
        return [sum(1 for b, c in zip(bs, cs) if b <= y < c) for y in range(beta)]
    def rec(bs, cs, rem, cellsleft):
        if len(out) >= limit: return
        if cellsleft == 0:
            beta = cs[-1] if cs else 0
            if beta < (bs[-1] if bs else 0): return
            w = widths(bs, cs, beta)
            if min(w, default=1) >= 1 and Counter(w) == rem:
                out.append((list(bs), list(cs)))
            return
        b0 = bs[-1] if bs else 0; c0 = cs[-1] if cs else 0
        for h in sorted(rem):
            if rem[h] == 0 or h > cellsleft: continue
            for b in range(b0, c0 + 1):   # keep shape connected: b <= previous c (no empty rows)
                c = b + h
                if c < c0: continue
                rem[h] -= 1; bs.append(b); cs.append(c)
                rec(bs, cs, rem, cellsleft - h)
                bs.pop(); cs.pop(); rem[h] += 1
    rec([], [], +T, cells)
    return out
if __name__ == "__main__":
    for a in range(1, 10, 2):
        T = [v for v in range(1, a+1) for _ in (0, 1)] + [a+1]
        S = shapes(T, 3)
        print(a, len(S), S[:3], flush=True)
