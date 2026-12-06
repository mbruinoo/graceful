#!/usr/bin/env python3
"""Punctured window P_m = [-m,m] minus {0}.  Odd-symmetric self-similar permutations correspond to a permutation sigma
   of [1,m] and a type for each x: 'd' (value |sigma(x)-x|, sigma(x) != x) or 's' (value sigma(x)+x <= m),
   with the m values exactly 1..m.  Then psi(x) = sigma(x) (type d) or -sigma(x) (type s), psi(-x) = -psi(x).
   Search (smallest m first) and print solutions.   Usage: punct.py MMAX"""
import sys
def solve(m):
    sigma = {}; used_img = set(); used_v = set(); typ = {}
    xs = list(range(m, 0, -1))
    def rec(i):
        if i == m: return True
        x = xs[i]
        for y in range(1, m + 1):
            if y in used_img: continue
            for t, v in (('s', x + y), ('d', abs(x - y))):
                if 1 <= v <= m and v not in used_v and not (t == 'd' and v == 0):
                    sigma[x] = y; typ[x] = t; used_img.add(y); used_v.add(v)
                    if rec(i + 1): return True
                    del sigma[x]; del typ[x]; used_img.discard(y); used_v.discard(v)
        return False
    return (sigma, typ) if rec(0) else None
def psi_from(m, sol):
    sigma, typ = sol; psi = {}
    for x in range(1, m + 1):
        y = sigma[x] if typ[x] == 'd' else -sigma[x]
        psi[x] = y; psi[-x] = -y
    return psi
if __name__ == '__main__':
    for m in range(1, int(sys.argv[1]) + 1):
        sol = solve(m)
        if not sol: print(m, 'none'); continue
        psi = psi_from(m, sol); I = [x for x in range(-m, m + 1) if x]
        assert sorted(psi.values()) == I and sorted(psi[x] - x for x in I) == I
        print(m, ' '.join('%d%s%d' % (x, '+' if sol[1][x] == 's' else '~', sol[0][x]) for x in range(1, m + 1)))
