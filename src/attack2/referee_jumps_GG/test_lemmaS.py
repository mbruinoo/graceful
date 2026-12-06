# Lemma S exhaustive: all nondecreasing b <= c in [0,beta]^alpha, alpha+beta <= N.
# Checks: rho is a permutation of [1,alpha+beta]; jumps = {c_i-b_i} u {-w_y}.
# Also: Ferrers (b=0) gives lambda' u (-lambda); rectangle gives {u^v,(-v)^u};
# ribbons (b_1=0, b_{i+1}=c_i-1, c_alpha=beta, heights>=1) give one unimodal cycle;
# and "order-preserving realisations = Lemma S" (derangement case: 321-avoiding).
import itertools, sys
from common import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10

def nondec(alpha, beta):
    return itertools.combinations_with_replacement(range(beta + 1), alpha)

def cycles(rho):
    D = len(rho); seen = [False] * D; cs = []
    for s in range(D):
        if seen[s]: continue
        c = []; x = s
        while not seen[x]:
            seen[x] = True; c.append(x + 1); x = rho[x] - 1
        cs.append(c)
    return cs

def unimodal_cycle(rho):
    cs = cycles(rho)
    if len(cs) != 1: return False
    D = len(rho)
    c = cs[0]; i = c.index(1); c = c[i:] + c[:i]
    k = c.index(D)
    return all(c[j] < c[j + 1] for j in range(k)) and all(c[j] > c[j + 1] for j in range(k, D - 1))

tot = 0; bad = 0; ferr = 0; rib = 0; ribbad = 0
imgs = set()
for D in range(1, N + 1):
    for alpha in range(0, D + 1):
        beta = D - alpha
        for b in nondec(alpha, beta):
            for c in nondec(alpha, beta):
                if any(x > y for x, y in zip(b, c)): continue
                rho = lemmaS(list(b), list(c), beta)
                tot += 1
                if not is_perm(rho) or jumps(rho) != lemmaS_multiset(b, c, beta): bad += 1
                if D <= 8: imgs.add(tuple(rho))
                if all(x == 0 for x in b):
                    lam = sorted([-v for v in lemmaS_multiset(b, c, beta) if v < 0 or False], reverse=True)
                    # lambda = row widths (nonzero), lambda' = column heights
                    rows = [sum(1 for ci in c if ci > y) for y in range(beta)]
                    lamr = sorted([r for r in rows if r > 0], reverse=True)
                    conj = [sum(1 for r in lamr if r > j) for j in range(lamr[0] if lamr else 0)]
                    colsnz = sorted([ci for ci in c if ci > 0], reverse=True)
                    ferr += 1
                    if colsnz != conj: bad += 1
                # ribbon
                if alpha >= 1 and beta >= 1 and b[0] == 0 and c[-1] == beta and all(ci > bi for bi, ci in zip(b, c)) \
                   and all(b[i + 1] == c[i] - 1 for i in range(alpha - 1)):
                    rib += 1
                    if not unimodal_cycle(rho): ribbad += 1
print("Lemma S instances", tot, "failures", bad, "Ferrers instances", ferr, "ribbons", rib, "ribbon not unimodal cycle", ribbad)
# rectangles
rb = 0
for u in range(1, 12):
    for v in range(1, 12):
        rho = lemmaS([0] * v, [u] * v, u)
        if jumps(rho) != sorted([u] * v + [-v] * u) or not is_perm(rho): rb += 1
print("rectangles u,v<=11 failures", rb)

# Order-preserving characterisation: up-arcs (rho(x)>=x? we use >x and fixed pts) order preserving
def op(rho):
    D = len(rho)
    up = [(x + 1, rho[x]) for x in range(D) if rho[x] > x + 1]
    dn = [(x + 1, rho[x]) for x in range(D) if rho[x] < x + 1]
    ok = lambda arcs: all(arcs[i][1] < arcs[i + 1][1] for i in range(len(arcs) - 1))
    return ok(up) and ok(dn)
def av321(p):
    n = len(p)
    best = []  # longest decreasing subsequence check
    for i in range(n):
        for j in range(i + 1, n):
            if p[i] > p[j]:
                for k in range(j + 1, n):
                    if p[j] > p[k]: return False
    return True
for D in range(1, 9):
    der_op = set(); der_321 = set(); jm_op = set(); jm_S = set()
    for p in itertools.permutations(range(1, D + 1)):
        p = list(p)
        if op(p): jm_op.add(tuple(jumps(p)))
        if all(p[i] != i + 1 for i in range(D)):
            if op(p): der_op.add(tuple(p))
            if av321(p): der_321.add(tuple(p))
    Sder = set(r for r in imgs if len(r) == D and all(r[i] != i + 1 for i in range(D)))
    jm_S = set(tuple(jumps(list(r))) for r in imgs if len(r) == D)
    print("D", D, "derangements: OP", len(der_op), "321-av", len(der_321), "LemmaS", len(Sder),
          "OP==321", der_op == der_321, "OP==LemmaS", der_op == Sder,
          "| jump multisets: OP", len(jm_op), "LemmaS", len(jm_S), "equal", jm_op == jm_S)
