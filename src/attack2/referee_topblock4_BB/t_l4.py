import json, sys
from tb import *
U = json.load(open(DATA + '/bases_unified.json'))
LIM = 3_000_000
def run(m):
    classes = (1, -1, 3) if m % 2 else (0, 2, -2)
    allc = sorted(set(classes) | {2 - e for e in classes})
    st = {e: set(int(t) for t in U.get(f"{m}:{e}", {})) for e in allc}
    L = {e: (min(st[e]) if st[e] else None) for e in allc}
    print(f"m={m}: stored starts L_e =", L, " stored counts", {e: len(st[e]) for e in allc})
    der = {e: {} for e in allc}   # T -> (s, Tp) or 'base'
    nopred = {e: [] for e in allc}; multi = {e: [] for e in allc}
    for T in range(0, LIM):
        for e in allc:
            if (T + e) % 3: continue
            if T in st[e]: der[e][T] = 'base'; continue
            ep = 2 - e
            if L[ep] is None: continue
            cands = []
            for s in (1, 4, 7):
                if (T - s - ep) % 3: continue
                Tp = (T - s - ep) // 3
                if Tp % 3 == (-ep) % 3 and Tp >= L[ep]: cands.append((s, Tp))
            # a predecessor must itself be derivable (stored or derived earlier: Tp < T)
            good = [(s, Tp) for s, Tp in cands if Tp in der[ep]]
            if len(good) > 1: multi[e].append(T)
            if good: der[e][T] = good[0]
            elif T >= (L[e] if L[e] is not None else 0): nopred[e].append(T)
    for e in allc:
        if L[e] is None: print(f"  e={e}: no stored blocks"); continue
        gaps = nopred[e]
        print(f"  e={e}: T>=L_e={L[e]}, T<{LIM}, T=-e mod 3 without derivation: {len(gaps)} first {gaps[:12]}; T with >1 valid s: {len(multi[e])}")
        bound = 3 * L[2 - e] + 12 if L[2 - e] is not None else None
        if bound:
            miss = [T for T in range(L[e], bound + 1) if (T + e) % 3 == 0 and T not in der[e]]
            print(f"     range [L_e, 3 L_partner + 12] = [{L[e]}, {bound}]: T in class missing a block: {miss}")
for m in (1, 2): run(m)
