"""solve.py WORD NODE PLACE [LIMIT] : alpha-labellings of the caterpillar WORD with spine node NODE (or L+i for leaf i) at PLACE. Sums filled 0,1,2,... ; prints places of all spine nodes / leaves and the number found."""
import sys
def tree(w):
    L = len(w); ad = [[] for _ in range(L)]; cls = [i & 1 for i in range(L)]
    for i in range(L - 1): ad[i].append(i + 1); ad[i + 1].append(i)
    for i, c in enumerate(w):
        for _ in range(int(c)): k = len(ad); ad.append([i]); ad[i].append(k); cls.append(1 - (i & 1))
    return ad, cls
def solve(w, v, t, limit=10**9, cap=10**8):
    ad, cls = tree(w); n = len(ad); f = cls.count(0); g = n - f; sz = (f, g); pos = [-1] * n; row = [[-1] * f, [-1] * g]; used = [0] * (n - 1); out = []; cnt = [0]
    def ok(u, p):
        T = []
        for x in ad[u]:
            if pos[x] >= 0:
                q = pos[x] + p
                if q > n - 2 or used[q] or q in T: return None
                T.append(q)
        return T
    def put(u, p):
        T = ok(u, p)
        if T is None: return None
        pos[u] = p; row[cls[u]][p] = u
        for q in T: used[q] = 1
        return T
    def rem(u, T):
        for q in T: used[q] = 0
        row[cls[u]][pos[u]] = -1; pos[u] = -1
    def rec(s):
        cnt[0] += 1
        if cnt[0] > cap: return True
        while s < n - 1 and used[s]: s += 1
        if s == n - 1:
            out.append(pos[:]); return len(out) >= limit
        for i in range(max(0, s - g + 1), min(s, f - 1) + 1):
            j = s - i; x = row[0][i]; y = row[1][j]
            if x >= 0 and y >= 0: continue
            if x >= 0 or y >= 0:
                a, p = (x, j) if x >= 0 else (y, i); seen = 0
                for u in ad[a]:
                    if pos[u] < 0:
                        if len(ad[u]) == 1 and u != v:
                            if seen: continue
                            seen = 1
                        T = put(u, p)
                        if T is not None:
                            r = used[s] and rec(s + 1); rem(u, T)
                            if r: return True
            else:
                for u in range(n):
                    if cls[u] == 0 and pos[u] < 0:
                        for z in ad[u]:
                            if pos[z] < 0:
                                T = put(u, i)
                                if T is None: continue
                                S = put(z, j)
                                if S is not None:
                                    r = rec(s + 1); rem(z, S)
                                    if r: rem(u, T); return True
                                rem(u, T)
        return False
    if v is not None and put(v, t) is None: return [], False
    rec(0); return out, cnt[0] > cap
if __name__ == "__main__":
    w = sys.argv[1]; L = len(w); S, cut = solve(w, int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 10**9)
    print(w, "found", len(S), "(cut off)" if cut else "")
    for p in S[:40]: print("  spine", *p[:L], "| leaves", *p[L:])
