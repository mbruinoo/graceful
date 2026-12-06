import sys
def solve(M, g):
    A = list(range(2, M+1)); B = set(range(1, M+2)) - {2*g-M-2, M+2-g}
    S = [s for s in range(3, 2*M+2, 2) if s != g]
    if len(B) != len(A) or len(S) != len(A): return None
    out = []
    def rec(t, Bs, As):
        if t == len(S): return True
        s = S[t]
        for a in list(As):
            b = s - a
            if b in Bs:
                As.remove(a); Bs.remove(b); out.append((a, b))
                if rec(t+1, Bs, As): return True
                As.add(a); Bs.add(b); out.pop()
        return False
    return out if rec(0, set(B), set(A)) else None
for m in range(9, 60, 2):
    M = (m-3)//2; ok = []
    for h in range((m+5)//2, m+1):
        if h % 4 != 3: continue
        g = (h-1)//2
        r = solve(M, g)
        if r: ok.append((h, sorted(r)))
    print(m, m % 6, [(h) for h, r in ok])
