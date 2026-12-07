"""Own check of the helper's Theorem M (mixed23): for a + b = 2m+1 an explicit block of a legs of length 2 and
b legs of length 3 at offset m.  I do NOT use the helper's CP rule: I find the two permutations by search
(D3 = displacements of phi on [0,b-1], D2 = displacements of psi on [0,a-1], D3 u D2 = [-m,m]) and then build
the legs by the helper's Lemma D formula and verify the block from the definition.  Tests Lemma D, small m."""
import itertools, sys
def check(m, legs):
    N = sum(len(l) for l in legs); labs = sorted(x for l in legs for x in l); lens = []
    for l in legs:
        prev = 0; last = 10**9
        for x in l:
            d = abs(x-prev); assert d < last; last = d; lens.append(d); prev = x
    assert labs == list(range(m+1, m+N+1)) and sorted(lens) == list(range(m+1, m+N+1))
tot = 0
for m in range(1, 5):
    for b in range(0, 2*m+2):
        a = 2*m+1-b; found = False
        for phi in itertools.permutations(range(b)):
            D3 = {phi[v]-v for v in range(b)}
            if len(D3) < b or any(abs(d) > m for d in D3): continue
            need = set(range(-m, m+1)) - D3
            for psi in itertools.permutations(range(a)):
                if {psi[v]-v for v in range(a)} == need:
                    legs = [(5*m+3+phi[v], 2*m+1+phi[v]-v, 3*m+2+phi[v]) for v in range(b)] + [(3*m+2+b+psi[v], 2*m+1+psi[v]-v) for v in range(a)]
                    check(m, legs); found = True; break
            if found: break
        assert found, (m, a, b); tot += 1
print("Lemma D blocks verified from the definition for every split a+b = 2m+1, m = 1..4:", tot)
