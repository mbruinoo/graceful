# Staircase template for the design, in pi-form (pi = n+1-sigma):
# blocks B_{q-1}, ..., B_1, B_0 left to right; pi(c) = c + j on B_j; after B_j (j>=1) a wrap column -> j.
import sys, itertools
from collections import Counter
def build(lens, n):
    q = len(lens)  # lens[j] = |B_j|, j = q-1..0 order given as list for j=q-1 first
    pi = {}; c = 1
    for idx, L in enumerate(lens):
        j = q - 1 - idx
        for _ in range(L): pi[c] = c + j; c += 1
        if j >= 1: pi[c] = j; c += 1
    if c - 1 != n or sorted(pi.values()) != list(range(1, n+1)): return None
    return pi
def check(pi, n, p, q):
    # need S: one column per jump class {k, -k-1}, k<q; D-values exactly 1..p
    dval = {c: abs(c + pi[c] - n - 1) for c in pi}
    need = Counter(range(1, p+1))
    have = Counter(dval.values())
    extra = have - need
    if need - have: return None
    # extra (q columns) must be removable: choose S
    cls = {}
    for c in pi:
        j = pi[c] - c
        k = j if j >= 0 else -j - 1
        if k < q: cls.setdefault(k, []).append(c)
    # brute force: choose one column per class whose removal leaves exactly need
    for choice in itertools.product(*[cls.get(k, []) for k in range(q)]):
        rem = Counter(dval[c] for c in choice)
        if have - rem == need and not (rem - have): return choice
    return None
if __name__ == "__main__":
    q = int(sys.argv[1]); P = int(sys.argv[2])
    for p in range(0, P+1):
        n = p + q; sols = []
        L = n - (q - 1)
        for comp in itertools.product(range(0, L+1), repeat=q):
            if sum(comp) != L: continue
            pi = build(list(comp), n)
            if pi is None: continue
            S = check(pi, n, p, q)
            if S: sols.append((comp, S))
        print(p, q, len(sols), sols[:4], flush=True)
