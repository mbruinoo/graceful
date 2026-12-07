"""Post-process skel output: nullspace of the class equations, positive cone,
range of k/M (M = 2m+1).  Report skeletons with k/M range meeting (2, 3)."""
import sys
import sympy as sp
from scipy.optimize import linprog

def parse(line):
    a, b = line.split('|')
    nul, C = map(int, a.split())
    cl = []
    for t in b.split():
        o, d, i, sg = t.split(',')
        cl.append((int(o), int(d), int(i), sg))
    return nul, C, cl

def system(cl):
    s = len(cl); S2 = 2*s
    outs = [c[0] for c in cl]
    # cycles of pi on class index
    idx = {c[0]: n for n, c in enumerate(cl)}
    cyc = [-1]*s; C = 0
    for i in range(s):
        if cyc[i] < 0:
            j = i
            while cyc[j] < 0:
                cyc[j] = C; j = idx[cl[j][1]]
            C += 1
    wv = {}
    for n, (o, d, i, sg) in enumerate(cl):
        wv[o] = cyc[n]; wv[i] = cyc[n]
    F = {}; acc = [0]*(C+1)
    for j in range(S2):
        f = acc[:]; f[C] += 1; f[wv[j]] += 1; F[j] = f
        acc[wv[j]] += 2
    rows = []
    for (o, d, i, sg) in cl:
        sgn = -1 if sg == '-' else 1
        rows.append([F[i][v] - F[o][v] - sgn*F[d][v] for v in range(C+1)])
    return sp.Matrix(rows), cyc, C

def analyse(cl):
    A, cyc, C = system(cl)
    N = A.nullspace()
    if not N: return None
    # k coefficient: k = sum over classes w_cyc
    kc = [0]*(C+1)
    for c in cyc: kc[c] += 1
    # LP over nullspace coords y: x = B y, x_c >= 1 (c < C), x_M = 1 normalisation -> min/max k
    B = sp.Matrix.hstack(*N)
    import numpy as np
    Bn = np.array(B.tolist(), dtype=float)
    nb = Bn.shape[1]
    # constraints: x_c >= eps*x_M  ->  -(B_c - eps B_M) y <= 0 ; x_M = 1
    eps = 1e-6
    Aub = [-(Bn[c] - eps*Bn[C]) for c in range(C)]
    bub = [0]*C
    Aeq = [Bn[C]]; beq = [1]
    kvec = np.array(kc, dtype=float) @ Bn
    res = []
    for sgn in (1, -1):
        r = linprog(sgn*kvec, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=[(None, None)]*nb)
        if r.status != 0: return ('unb' if r.status == 3 else None)
        res.append(sgn*r.fun)
    return res[0], res[1], [list(v) for v in N], cyc

if __name__ == '__main__':
    for line in open(sys.argv[1]):
        nul, C, cl = parse(line)
        r = analyse(cl)
        if r is None: continue
        if r == 'unb': print('UNB', line.strip()); continue
        lo, hi, N, cyc = r
        if hi > 2 + 1e-9 and lo < 3 - 1e-9:
            print(f"k/M in [{lo:.4f},{hi:.4f}] nul {nul} C {C} | {line.split('|')[1].strip()} | null {N}")
