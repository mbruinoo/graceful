"""Build rho by the Folding Lemma (referee's own builder) for every (p,q), p,q <= PMAX,
in each family's stated range AND in its 'all lengths >= 0' range, and compare the
jump multiset of rho with F(p,q) exactly. Also checks the theorem-level coverage claims."""
import sys
from collections import Counter
from families import FAMS, build, Fmultiset

PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200

def instance(F, s, qq):
    fam = FAMS[F][0]
    p, n, blocks = fam(s, qq)
    lens = [B[3] - B[2] + 1 for B in blocks]
    return p, n, blocks, min(lens) >= 0

def check(F, s, qq):
    p, n, blocks, ok = instance(F, s, qq)
    tau, mark, rho = build(blocks, n)
    N = 2*n
    assert sorted(rho[1:]) == list(range(1, N+1))
    jumps = sorted(rho[x] - x for x in range(1, N+1))
    return jumps == Fmultiset(p, qq)

counts = Counter(); extra = Counter(); fails = []
covered = set()
for F, (fam, st, par) in FAMS.items():
    for qq in range(1, PMAX+1):
        for s in range(0, PMAX+1):
            p, n, blocks, ge0 = instance(F, s, qq)
            if p > PMAX: continue
            stv = st(s, qq)
            if not (stv or ge0): continue
            if stv and not ge0:
                fails.append((F, p, qq, "stated but negative length")); continue
            good = check(F, s, qq)
            if not good: fails.append((F, p, qq, "jump multiset wrong" + ("" if stv else " (extended range)")))
            if stv: counts[F] += 1; covered.add((p, qq)) if good else None
            else:
                extra[F] += 1
                if good and qq <= 12: print(f"  {F}: also works outside stated range at (p,q)=({p},{qq})")
print("instances in stated range (p,q <= %d):" % PMAX, dict(counts))
print("instances with lengths>=0 outside stated range:", dict(extra))
print("failures:", len(fails), fails[:10])

# Theorem-level coverage
t1 = [(p, qq) for qq in range(1, PMAX+1) for p in range(1, PMAX+1, 2) if p >= 2*qq - 1]
miss1 = [x for x in t1 if x not in covered]
t2 = [(p, qq) for qq in range(1, PMAX+1) for p in range(0, PMAX+1, 2)
      if p >= 6*qq - 2 or (2*qq <= p and 3*p <= 8*qq - 8)]
miss2 = [x for x in t2 if x not in covered]
print("Theorem 1 points:", len(t1), "not covered:", len(miss1), miss1[:10])
print("Theorem 2 points:", len(t2), "not covered:", len(miss2), miss2[:10])
over = [x for x in covered if x not in set(t1) | set(t2)]
print("family points outside the theorem statements:", len(over), sorted(over)[:10])
for qq in (1, 2, 3, 4):
    print(f" q={qq}: A/B odd p covered <=40:", sorted(p for (p, b) in covered if b == qq and p % 2 and p <= 40),
          "| C/D/E even p covered <=40:", sorted(p for (p, b) in covered if b == qq and p % 2 == 0 and p <= 40))
