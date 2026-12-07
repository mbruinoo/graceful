"""Families Q and P built from the WRITTEN TABLES of windowlast/REPORT.md."""
import sys; sys.dont_write_bytecode = True
from defcheck import check

def rng(a, b): return range(a, b+1)

# (outers, d(x), inner(x), type)   type 'S' sum (inner = outer + d), 'D' difference (inner = outer - d)
def Q_table(m):
    return [
        ('L1', rng(m+1, 2*m),     lambda x: x+7*m+3, lambda x: 2*x+7*m+3, 'S'),
        ('L2', rng(2*m+1, 3*m+1), lambda x: x+5*m+2, lambda x: 2*x+5*m+2, 'S'),
        ('L3', rng(3*m+2, 4*m),   lambda x: x-m,     lambda x: 2*x-m,     'S'),
        ('L4', rng(4*m+1, 5*m),   lambda x: x-3*m+1, lambda x: 2*x-3*m+1, 'S'),
        ('L5', rng(7*m+3, 8*m+1), lambda y: y-3*m-1, lambda y: 2*y-3*m-1, 'S'),
        ('L6', [8*m+2],           lambda y: 3*m+1,   lambda y: 5*m+1,     'D'),
        ('L7', [8*m+3],           lambda y: m+1,     lambda y: 7*m+2,     'D'),
        ('L8', rng(8*m+4, 9*m+2), lambda y: y-5*m-2, lambda y: 2*y-5*m-2, 'S'),
        ('L9', [9*m+3],           lambda y: 4*m+1,   lambda y: 5*m+2,     'D')]

def P_table(m):
    return [
        ('L1', rng(m+1, 2*m),     lambda x: x+7*m+2, lambda x: 2*x+7*m+2, 'S'),
        ('L2', rng(2*m+1, 3*m+1), lambda x: x+5*m+1, lambda x: 2*x+5*m+1, 'S'),
        ('L3', rng(3*m+2, 4*m),   lambda x: x-m,     lambda x: 2*x-m,     'S'),
        ('L4', rng(4*m+1, 5*m-2), lambda x: x-3*m+1, lambda x: 2*x-3*m+1, 'S'),
        ('L5', [7*m+2],           lambda y: 2*m,     lambda y: 5*m+2,     'D'),
        ('L6', rng(7*m+3, 8*m-1), lambda y: y-3*m-1, lambda y: 2*y-3*m-1, 'S'),
        ('L7', [8*m],             lambda y: m+1,     lambda y: 7*m-1,     'D'),
        ('L8', [8*m+1],           lambda y: 3*m+1,   lambda y: 5*m,       'D'),
        ('L9', rng(8*m+2, 9*m-1), lambda y: y-5*m,   lambda y: 2*y-5*m,   'S'),
        ('L10', [9*m],            lambda y: 4*m+1,   lambda y: 5*m-1,     'D'),
        ('L11', [9*m+1],          lambda y: 4*m,     lambda y: 5*m+1,     'D'),
        ('L12', [9*m+2],          lambda y: 2*m+1,   lambda y: 7*m+1,     'D')]

def build(table, m):
    legs = []
    for name, outs, df, inf, typ in table(m):
        for o in outs:
            d, i = df(o), inf(o)
            assert (i == o + d) if typ == 'S' else (i == o - d), (name, m, o)
            legs.append((i, o))
    return legs

def Q(m): return build(Q_table, m)
def P(m): return build(P_table, m)

if __name__ == '__main__':
    import importlib.util, os
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    here = os.path.dirname(os.path.abspath(__file__))
    wl = os.path.join(here, '..', 'explore', 'windowlast')
    sys.path.insert(0, wl)
    import famq, famp
    badQ = [(m, r) for m in range(1, M+1) if (r := check(m, 6*m+1, Q(m)))]
    badP = [(m, r) for m in range(3, M+1) if (r := check(m, 6*m-1, P(m)))]
    print("Q: m=1..%d failures %s" % (M, badQ[:5]))
    print("P: m=3..%d failures %s" % (M, badP[:5]))
    diffQ = [m for m in range(1, M+1) if sorted(Q(m)) != sorted(map(tuple, famq.Q_legs(m)))]
    diffP = [m for m in range(3, M+1) if sorted(P(m)) != sorted(map(tuple, famp.P_legs(m)))]
    print("differs from famq.Q_legs:", diffQ[:5], " from famp.P_legs:", diffP[:5])
    for m in (1, 2):
        print("P at m=%d:" % m, check(m, 6*m-1, P(m)))
    for m in (1, 2, 3, 4):
        print("Q m=%d empty groups:" % m, [g[0] for g in Q_table(m) if len(list(g[1])) == 0],
              " P m=%d empty:" % m, [g[0] for g in P_table(m) if len(list(g[1])) == 0] if m >= 3 else '-')
