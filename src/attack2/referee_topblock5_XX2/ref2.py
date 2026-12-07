import sys, random
sys.dont_write_bytecode = True
from ref import valid, split_at, D, tb5, eqs
print("PART 3")
cnt = 0; bad = 0
for key, blocks in D.items():
    m = int(key.split(':')[0]); kind = key.split(':')[1]
    for t, legs in blocks.items():
        t = int(t); legs = [tuple(x) for x in legs]
        cnt += 1
        if not valid(m, legs): bad += 1; print("invalid", key, t); continue
        k = len(legs)
        if kind == 'direct':
            if k != t: bad += 1; print("k mismatch", key, t, k)
        else:
            e = int(kind)
            if k != t + (e-m)//2: bad += 1; print("legcount", key, t, k)
            if not split_at(legs, t): bad += 1; print("nosplit", key, t)
            if m + 2*k != 2*t + e: bad += 1; print("top", key, t)
print("stored blocks checked", cnt, "bad", bad)
# rebuild
for m in (3, 5):
    nb = 0; fb = 0
    for k in range(2*m+1, 3001):
        legs, how = tb5.build(m, k)
        if legs is None or len(legs) != k or not valid(m, legs): fb += 1; print("FAIL", m, k, how)
        nb += 1
    print("m", m, "rebuilt", nb, "fail", fb)
# families
fam = 0
for c in (2, 5, 8):
    for T in range(1, 121):
        h = tb5.H(c, T)
        j = 2*T + c
        if h is None or len(h) != j or not valid(T, h) or not split_at(h, 2*T + c - 1): print("fam fail", c, T); fam += 1
print("families T<=120 fail", fam)

print("PART 4")
def mymerge(B, T, topB, Hl, S):
    # B has split T, H has split S, shift per lemma
    d1 = S - T; d2 = topB - T
    f1 = lambda z: z + d1 if z > T else z
    f2 = lambda z: z + d2 if z > S else z
    return [(f1(u), f1(v)) for u, v in B] + [(f2(u), f2(v)) for u, v in Hl]
random.seed(7)
items = []
for key in D:
    m = int(key.split(':')[0]); kind = key.split(':')[1]
    if kind != 'direct':
        for t in D[key]: items.append((m, int(kind), int(t)))
n = 0; badm = 0
# stored sources + random rebuilt (recursive) sources
extra = []
for m in (3,5):
    for e in (1,-1,3):
        for T in range(1, 700):
            if (T+e)%3==0 and T >= min(int(t) for t in D[f"{m}:{e}"]):
                extra.append((m,e,T))
pool = items*3 + extra
while n < 4000:
    m, e, T = random.choice(pool)
    B = tb5.cls(m, e, T)
    s = random.choice((1,4,7)); c = s+1
    Hl = tb5.H(c, T)
    topB = 2*T + e
    S = 2*T + s
    R = mymerge(B, T, topB, Hl, S)
    R2 = tb5.merge(B, T, topB, Hl, S)
    Tn = 3*T + s + e; en = 2 - e
    ok = (sorted(R) == sorted(R2) and valid(m, R) and split_at(R, Tn) and m + 2*len(R) == 2*Tn + en and len(R) == Tn + (en-m)//2
          and split_at(B, T) and max(max(u,v) for u,v in B) == topB)
    if not ok: badm += 1; print("merge bad", m, e, T, s)
    n += 1
print("merges", n, "bad", badm)
