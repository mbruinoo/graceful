#!/usr/bin/env python3
"""Self-similar sets: I has a permutation psi with {psi(x)-x} = I (multiset, each once)."""
import itertools, sys
sys.setrecursionlimit(10000)

def selfsim(I, want_all=False, odd=False):
    """Return a psi (dict) or None. If odd, require psi(-x) = -psi(x)."""
    I = sorted(I); S = set(I)
    jumps_left = set(I); targets_left = set(I); psi = {}
    order = sorted(I, key=lambda x: -abs(x))
    sols = []
    def rec(idx):
        if idx == len(order):
            sols.append(dict(psi)); return not want_all
        x = order[idx]
        if x in psi: return rec(idx + 1)
        for d in list(jumps_left):
            y = x + d
            if y not in targets_left: continue
            if odd:
                if x == 0:
                    if y != 0: continue
                else:
                    # set psi(-x) = -y with jump -d
                    if -d not in jumps_left or -y not in targets_left: continue
                    if (-d == d) or (-y == y): continue
                    psi[x] = y; psi[-x] = -y
                    jumps_left.discard(d); jumps_left.discard(-d); targets_left.discard(y); targets_left.discard(-y)
                    if rec(idx + 1): return True
                    del psi[x]; del psi[-x]
                    jumps_left.add(d); jumps_left.add(-d); targets_left.add(y); targets_left.add(-y)
                    continue
            psi[x] = y; jumps_left.discard(d); targets_left.discard(y)
            if rec(idx + 1): return True
            del psi[x]; jumps_left.add(d); targets_left.add(y)
        return False
    rec(0)
    if want_all: return sols
    return sols[0] if sols else None

def is_selfsim_perm(I, psi):
    I = set(I)
    if set(psi) != I or set(psi.values()) != I: return False
    j = [psi[x] - x for x in I]
    return sorted(j) == sorted(I)

def symmetric_selfsim_sets(m):
    """all symmetric self-similar subsets of [-m,m] (nonempty)."""
    pos = list(range(1, m + 1)); out = {}
    for z in (0, 1):
        for r in range(0, m + 1):
            for c in itertools.combinations(pos, r):
                I = ([0] if z else []) + list(c) + [-x for x in c]
                if not I: continue
                p = selfsim(I)
                if p is not None: out[frozenset(I)] = p
    return out

def partitions(m, sets):
    W = frozenset(range(-m, m + 1)); res = []
    bylow = {}
    for s in sets:
        bylow.setdefault(min(s), []).append(s)
    def rec(left, cur):
        if not left: res.append(list(cur)); return
        x = min(left)
        for s in bylow.get(x, []):
            if s <= left:
                cur.append(s); rec(left - s, cur); cur.pop()
    rec(W, [])
    return res

if __name__ == '__main__':
    for m in range(1, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 9):
        ss = symmetric_selfsim_sets(m)
        ps = partitions(m, ss)
        pats = sorted(set(tuple(sorted(len(b) for b in p)) for p in ps))
        print(m, 'sets', len(ss), 'partitions', len(ps), 'patterns', pats)
