#!/usr/bin/env python3
"""Room lemma of notes/proofs/lobster_middle_low.md, section 5: the six sums, in whole numbers, and (if scipy is there) the same by linear programming.
Unknowns: p q; N0=(m,n), O=(p-r,q-n), R0=(r,s), y=(u,v), y'=(U,V) as (side 0, side 1); e,f = the overshoots e1,e2 (at most 9); C = least distance.
v = e+n-s and U = f+r-m are put in at once."""
def vec(s):  # "2p-q+3" -> dict, '1' = constant
    import re; d = {}
    for sg, k, x in re.findall(r'([+-]?)(\d*)([a-zA-Z]?)', s.replace(' ', '')):
        if not k and not x: continue
        c = int(k or 1) * (-1 if sg == '-' else 1)
        for y, t in {'v': [('e', 1), ('n', 1), ('s', -1)], 'U': [('f', 1), ('r', 1), ('m', -1)]}.get(x, [(x or '1', 1)]): d[y] = d.get(y, 0) + c * t
    return d
def comb(*L):
    d = {}
    for c, a in L:
        for k, x in a.items(): d[k] = d.get(k, 0) + c * x
    return {k: x for k, x in d.items() if x}
P = {"y'": ('U', 'V'), 'N0': ('m', 'n'), 'O': ('p-r', 'q-n'), 'R0': ('r', 's'), 'y': ('u', 'v')}; O = list(P)
G = {}  # name -> form that is >= 0
for i in range(5):
    for j in range(i + 1, 6):
        a = comb(*[(1, vec(P[t][0])) for t in O[i:j]]); b = comb(*[(1, vec(P[t][1])) for t in O[i:j]]); r = ' '.join(O[i:j]); one = {'1': 1}
        G['b<=2a+1 ' + r] = comb((2, a), (-1, b), (1, one)); G['a<=2b+1 ' + r] = comb((2, b), (-1, a), (1, one)); G['a>=0 ' + r] = a; G['b>=0 ' + r] = b
G.update({k: vec(x) for k, x in {'turn': 'p+q+2-e-f-r-u-n-V', 'p': 'p-C', 'q': 'q-C', 'A': 'f+r+u-1-C', 'B': 'e+n+V-1-C', 'e': '9-e', 'f': '9-f'}.items()})
F1 = {'A': vec('v+1-p'), 'B': vec('u+2-q+n-s'), 'D': vec('u+2-V-n')}; F2 = {"A'": vec('U+1-q'), "B'": vec('V+2-p+r-m'), "D'": vec('V+2-u-r')}
SUMS = {  # case: (k, {inequality: multiplier}) ; the sum of all is k*(bound - C) >= 0
 "A A'": (3, {"a<=2b+1 y'": 2, 'a>=0 N0': 2, 'b>=0 R0': 4, 'b<=2a+1 y': 1, 'turn': 4, 'p': 1, 'A': 2, 'F1': 5, 'F2': 4}),
 "A B'": (3, {"b<=2a+1 y' N0": 2, 'b<=2a+1 N0 O': 2, 'a<=2b+1 R0': 2, 'b<=2a+1 y': 1, 'turn': 2, 'p': 3, 'e': 2, 'f': 2, 'F1': 5, 'F2': 4}),
 "A D'": (10, {"b<=2a+1 y' N0": 7, "b<=2a+1 y' N0 O": 1, 'a<=2b+1 R0': 4, 'b<=2a+1 y': 5, 'turn': 1, 'p': 10, 'e': 7, 'f': 15, 'F1': 13, 'F2': 9}),
 "B B'": (15, {"b<=2a+1 y' N0": 12, 'b<=2a+1 N0': 16, 'b<=2a+1 N0 O': 8, 'a<=2b+1 O R0': 7, 'a<=2b+1 R0': 14, 'a<=2b+1 R0 y': 18, 'turn': 36, 'p': 3, 'A': 12, 'F1': 42, 'F2': 48}),
 "B D'": (10, {"b<=2a+1 y' N0": 12, 'a<=2b+1 O R0': 3, 'a<=2b+1 R0': 6, 'a<=2b+1 R0 y': 1, 'turn': 3, 'q': 9, 'B': 1, 'f': 21, 'F1': 18, 'F2': 14}),
 "D D'": (5, {"b<=2a+1 y' N0": 2, 'a<=2b+1 R0 y': 3, 'A': 5, 'e': 6, 'f': 9, 'F1': 4, 'F2': 6})}
def main():
    bad = 0
    for case, (k, mu) in SUMS.items():
        f, g = case.split(); T = dict(G, F1=F1[f], F2=F2[g]); s = comb(*[(c, T[n]) for n, c in mu.items()]); ok = set(s) == {'1', 'C'} and s['C'] == -k and min(mu.values()) > 0; bad += not ok
        print(case, 'sum:', s, '-> C <= %g' % (s.get('1', 0) / k) if ok else 'WRONG')
    try: from scipy.optimize import linprog
    except ImportError: print('no scipy: linear programs skipped'); return bad
    V = list('pqmnrsuVefC')
    for f in F1:
        for g in F2:
            I = list(G.values()) + [F1[f], F2[g]]; r = linprog([-(x == 'C') for x in V], A_ub=[[-d.get(x, 0) for x in V] for d in I], b_ub=[d.get('1', 0) for d in I], bounds=[(None, None)] * len(V)); print('LP', f, g, round(-r.fun, 2)); bad += -r.fun > 31 + 1e-6
    return bad
if __name__ == '__main__': import sys; b = main(); print('ALL SUMS RIGHT, C <= 31' if not b else 'NOT RIGHT'); sys.exit(bool(b))
