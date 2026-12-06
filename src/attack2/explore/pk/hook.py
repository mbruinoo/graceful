# hook.py -- given big reflection blocks (hub_lo, hub_hi, c) for P(k), compute the leftover hubs/leaves/lengths
# and solve the leftover exactly by DFS (smallest length first).  Used to scan block templates.
import sys
sys.path.insert(0, '../a4even'); import resP
def leftover(k, blocks):
    hubs, need, leaves, Ls = resP.data(k)
    need = dict(need); lv = set(leaves); L = set(Ls); P = []
    for lo, hi, c in blocks:
        for h in range(lo, hi+1):
            f = c - h; d = abs(h - f)
            if need.get(h, 0) < 1 or f not in lv or d not in L: return None
            need[h] -= 1; lv.discard(f); L.discard(d); P.append((h, f))
    return {h: v for h, v in need.items() if v}, sorted(lv), sorted(L), P
def solve(need, lv, L, cap=10**6):
    need = dict(need); lv = set(lv); L = sorted(L); out = []; cnt = [0]
    def rec(i):
        cnt[0] += 1
        if cnt[0] > cap: return False
        if i == len(L): return True
        d = L[i]
        for h in [h for h in need if need[h]]:
            for f in (h - d, h + d):
                if f in lv:
                    need[h] -= 1; lv.discard(f); out.append((h, f))
                    if rec(i+1): return True
                    need[h] += 1; lv.add(f); out.pop()
        return False
    return out if rec(0) else None
