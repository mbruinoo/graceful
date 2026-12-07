import json, random, itertools
from tb import *
import gen, fam
random.seed(1)
U = json.load(open(DATA + '/bases_unified.json'))
# H pool by offset T: list of (legs, S) over ALL splits S of the block
Hpool = {}
def add_H(T, legs):
    for S in all_splits(T, legs):
        if S == T: continue
        Hpool.setdefault(T, []).append((legs, S))
for T in (1, 2, 3):
    for k in range(1, 8):
        for b in gen.blocks(T, k, limit=40): add_H(T, b)
for T in range(1, 25):
    for c in (2, 5, 8): add_H(T, fam.H(c, T))
# B pool: (m, legs, T) for each split T
Bpool = []
for m in (0, 1, 2, 3):
    for k in range(1, 8):
        for b in gen.blocks(m, k, limit=60): Bpool += [(m, b, T) for T in all_splits(m, b) if T > m]
for key, d in U.items():
    m, e = key.split(':'); m = int(m)
    if e == 'direct': continue
    for t, legs in d.items():
        legs = [tuple(x) for x in legs]
        Bpool += [(m, legs, T) for T in all_splits(m, legs) if T > m]
print("B entries", len(Bpool), " H offsets", {T: len(v) for T, v in Hpool.items() if T < 30} )
pos = fail = 0; claimed_bad = 0; tested = 0
for (m, B, T) in Bpool:
    for (H, S) in Hpool.get(T, []):
        if len(H) > 80: continue
        R = merge(B, m, T, H, S)
        tested += 1
        j = len(H); topB = m + 2*len(B); tB = topB - T
        ok = valid(m, R, len(B) + j) and is_split(R, S + tB) and (m + 2*(len(B)+j) - 2*(S + tB)) == 2*(j - S) - (topB - 2*T)
        if ok: pos += 1
        else: fail += 1; print("FAIL", m, T, S, len(B), len(H))
print("positive merges tested:", tested, "all claims hold:", pos, "failures:", fail)
# negative controls: T not a split of B  (H valid with some split S)
neg = negvalid = 0
negH = 0; negHvalid = 0
for m in (0, 1, 2, 3):
    for k in range(1, 8):
        for B in gen.blocks(m, k, limit=60):
            sp = set(all_splits(m, B))
            for T in range(m + 1, m + 2*k):
                if T in sp: continue
                for (H, S) in Hpool.get(T, [])[:60]:
                    R = merge(B, m, T, H, S); neg += 1
                    if valid(m, R, len(B) + len(H)): negvalid += 1
            # H whose S is not a split, B with a split T
            for T in sp:
                if T <= m or T == m + 2*k: continue
                for (H, S) in Hpool.get(T, [])[:200]:
                    sH = set(all_splits(T, H))
                    for S2 in range(T + 1, T + 2*len(H)):
                        if S2 in sH: continue
                        R = merge(B, m, T, H, S2); negH += 1
                        if valid(m, R, len(B) + len(H)): negHvalid += 1
print("negative control (T not a split of B): merges", neg, "valid results:", negvalid)
print("negative control (S not a split of H): merges", negH, "valid results:", negHvalid)
