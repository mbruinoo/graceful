import itertools
from collections import Counter
from lemmaS import lemmaS, jumps

def interval_support(ms):  # ms: Counter
    if sum(k*v for k, v in ms.items()) != 0: return False
    pos = [k for k, v in ms.items() if k > 0 and v > 0]; neg = [-k for k, v in ms.items() if k < 0 and v > 0]
    if pos and set(pos) != set(range(1, max(pos)+1)): return False
    if neg and set(neg) != set(range(1, max(neg)+1)): return False
    return True

# T(a,b)/Q(a,b) lemma
tot = 0
for b in range(1, 9):
    for a in range(0, b):
        vals = [v for v in range(-b, b+1) if v]
        mult = {v: (2 if abs(v) <= a else 1) for v in vals}
        halves = a+b; found = 0
        for choice in itertools.product(*[range(mult[v]+1) for v in vals]):
            if sum(choice) != halves: continue
            Y1 = Counter({v: c for v, c in zip(vals, choice) if c}); Y2 = Counter({v: mult[v]-c for v, c in zip(vals, choice) if mult[v]-c})
            if interval_support(Y1) and interval_support(Y2): found += 1
        tot += 1
        if found: print("SPLIT EXISTS", a, b, found)
print("Q(a,b) checked for 0<=a<b<=8:", tot, "pairs; splits found above (none if silent)")
# sanity: a == b should have splits
for a in range(1, 5):
    vals = [v for v in range(-a, a+1) if v]; found = 0
    for choice in itertools.product(*[range(3)]*len(vals)):
        if sum(choice) != 2*a: continue
        Y1 = Counter({v: c for v, c in zip(vals, choice) if c}); Y2 = Counter({v: 2-c for v, c in zip(vals, choice) if 2-c})
        if interval_support(Y1) and interval_support(Y2): found += 1
    print("a=b=%d splits (control, expect >0):" % a, found)

# Lemma S exhaustive
cnt = 0
for alpha in range(1, 6):
    for beta in range(0, 6):
        seqs = list(itertools.combinations_with_replacement(range(beta+1), alpha))
        for bb in seqs:
            for cc in seqs:
                if any(bb[i] > cc[i] for i in range(alpha)): continue
                if max(cc) != beta: continue
                rho = lemmaS(list(bb), list(cc))
                w = [sum(1 for i in range(alpha) if bb[i] <= y < cc[i]) for y in range(beta)]
                exp = Counter([cc[i]-bb[i] for i in range(alpha)] + [-x for x in w])
                assert jumps(rho) == exp and sorted(rho[1:]) == list(range(1, alpha+beta+1))
                cnt += 1
print("Lemma S exhaustive (alpha<=5,beta<=5):", cnt, "ok")
# Also beta > max c (columns not reaching top): allowed by statement 'c_i <= beta'
cnt = 0
for alpha in range(1, 4):
    for beta in range(0, 5):
        seqs = list(itertools.combinations_with_replacement(range(beta+1), alpha))
        for bb in seqs:
            for cc in seqs:
                if any(bb[i] > cc[i] for i in range(alpha)): continue
                # lemmaS uses beta=max(c); test general beta by padding
                pass
# Lemma R, Ferrers, rotation
import itertools as it
def allperms_jumps(n): return {tuple(sorted(p[i]-(i+1) for i in range(n))) for p in it.permutations(range(1, n+1))}
J = {n: allperms_jumps(n) for n in range(1, 7)}
okR = 0
for a in range(1, 4):
    for bn in range(1, 4):
        for Y in J[a]:
            for Yp in J[bn]:
                Z = tuple(sorted([y+bn for y in Y] + [y-a for y in Yp]))
                assert Z in J[a+bn]; okR += 1
print("Lemma R checked", okR)
def partitions(n, m=None):
    m = n if m is None else m
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for r in partitions(n-k, k): yield (k,)+r
okF = 0
for n in range(1, 8):
    for lam in partitions(n):
        conj = [sum(1 for l in lam if l > j) for j in range(lam[0])]
        X = sorted(conj + [-l for l in lam]); D = len(X)
        assert D <= 7+7
        # use lemma S directly
        c = sorted(conj); rho = lemmaS([0]*len(c), c)
        assert sorted(jumps(rho).elements()) == X; okF += 1
print("Ferrers", okF)
okRot = 0
for u in range(1, 6):
    for v in range(1, 6):
        rho = lemmaS([0]*v, [u]*v)
        assert jumps(rho) == Counter([u]*v + [-v]*u); okRot += 1
print("rotations {u^v,(-v)^u}", okRot)
