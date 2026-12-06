"""Dead end 'Inserting any block at one cut cannot raise q at fixed p'.
Model (as in the helper's cut.py docstring): rho realises F(p,q) on [1,D], D = 2(p+q);
cut m (between m and m+1); insert an interval of length L at the cut that is mapped onto
itself by a permutation beta; old points keep their arcs (shifted).  We look for any
(rho, m, beta) whose result realises F(p, q + L/2).
Exhaustive over all realisations rho of F(p,q) for D <= DMAX, L in {2,4}."""
import sys
from itertools import permutations
from collections import Counter

def realisations(p, q):
    D = 2*(p+q)
    vals = Counter([s*2*i for i in range(1, p+1) for s in (1, -1)] +
                   [s*(2*i-1) for i in range(1, q+1) for s in (1, -1)])
    rho = [0]*(D+1); used = [False]*(D+2)
    def rec(a):
        if a > D:
            yield rho[1:]; return
        for v in list(vals):
            if vals[v] == 0: continue
            b = a + v
            if 1 <= b <= D and not used[b]:
                used[b] = True; vals[v] -= 1; rho[a] = b
                yield from rec(a+1)
                used[b] = False; vals[v] += 1
    yield from rec(1)

def Fms(p, q):
    return Counter([s*2*i for i in range(1, p+1) for s in (1, -1)] +
                   [s*(2*i-1) for i in range(1, q+1) for s in (1, -1)])

def main():
    DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    for p in range(0, 5):
        for q in range(1, 8):
            D = 2*(p+q)
            if D > DMAX: continue
            nreal = 0; necessary = 0; hits = []
            for L in (2, 4):
                target = Fms(p, q + L//2)
                betas = [b for b in permutations(range(L))]
                for r in (realisations(p, q) if L == 2 else []):
                    pass
            reals = list(realisations(p, q))
            for r in reals:
                for m in range(0, D+1):
                    cross = [(a, r[a-1]) for a in range(1, D+1) if (a <= m < r[a-1]) or (r[a-1] <= m < a)]
                    if any((b - a) % 2 == 0 for a, b in cross): continue
                    necessary += 1
                    for L in (2, 4):
                        sh = lambda x: x if x <= m else x + L
                        old = Counter(sh(r[a-1]) - sh(a) for a in range(1, D+1))
                        target = Fms(p, q + L//2)
                        for beta in permutations(range(L)):
                            new = old + Counter(beta[i] - i for i in range(L))
                            # Counter addition drops zero/negatives; compare explicitly
                            allj = [sh(r[a-1]) - sh(a) for a in range(1, D+1)] + [beta[i] - i for i in range(L)]
                            if Counter(allj) == target:
                                hits.append((tuple(r), m, L, beta)); break
            print(f"p={p} q={q} D={D}: realisations {len(reals)}, (rho,cut) pairs with no even arc crossing {necessary}, "
                  f"successful insertions {len(hits)}" + (f"; first: rho={hits[0][0]} cut after {hits[0][1]} L={hits[0][2]} beta={hits[0][3]}" if hits else ""),
                  flush=True)

if __name__ == "__main__":
    main()
