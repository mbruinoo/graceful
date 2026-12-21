# pairsave.py: rows for the scratch store: the buildable lines of H(5;1,4) with two spares (stdin: allgr output), with the leaf kinds each one serves
import sys, json; sys.argv = ['check.py', '3']
from check import build, moves, nb, form, leaves
for l in sys.stdin:
    L = frozenset(tuple(map(int, e.split('-'))) for e in l.split())
    if len(L) > 1 and build(L):
        A = nb(L); print(json.dumps(dict(kind='line', tree='H(5;1,4) + 2 spares = (()()' + '(' * 5 + '(())(()(()()()()))' + ')' * 5 + ')', n=17, data=dict(why='all buildable lines of a tree with two spares and no universal line', line=' '.join('%d-%d' % e for e in sorted(L)), slots_that_peel_last=sorted({y for z, S in moves(L) if build(z) for y in S}), leaves_on_v=[y for y in leaves(L) if A[y] == [0]]))))
