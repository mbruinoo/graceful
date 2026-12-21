# nouniv.py < lines of allgr: with check.py's own peel, build and universal tests: buildable lines, universal ones, and which leaf kinds are last on SOME buildable line
import sys; sys.argv = ['check.py', '3']; from check import build, univ, moves, nb, form, leaves; import collections
sys.setrecursionlimit(10000); tot = b = u = su = 0; last = collections.Counter(); best = collections.Counter(); need = set()
for l in sys.stdin:
    L = frozenset(tuple(map(int, e.split('-'))) for e in l.split()); tot += 1; A = nb(L); K = {y: form(L, y) for y in leaves(L) if A[y] != [0]}; need |= set(K.values())
    static = {K[y] for z, S in moves(L) for y in S if y in K}; su += set(K.values()) <= static
    if build(L): b += 1; u += univ(L); g = {K[y] for z, S in moves(L) if build(z) for y in S if y in K}; last.update(g); best[len(g)] += 1
print('graceful lines', tot, ' universal without asking for buildable:', su, ' buildable', b, ' universal', u, ' leaf kinds', len(need), ' kinds that are last on some buildable line', len(last), ' lines by number of kinds that peel', dict(best), '\n  lines per kind (* marks the leaf):'); [print('   ', k, c) for k, c in last.items()]
