"""Every row of section 7, as written in the note, with exact fractions. For each row and each N residue mod 48:
find free values giving whole, distinct numbers in (0,N) whose set is the set of lengths, with room N/1000;
then repeat the identity with linear forms in (N, free variables) so that it holds on a whole region.
For 'u free' rows also ask u < c (chain starting at c)."""
import random, sys, re
from fractions import Fraction as F
from common import *

class Lin:
    def __init__(s, co, val): s.co = co; s.val = val
    @staticmethod
    def c(k): return Lin({}, F(0)) if k == 0 else NotImplemented
    def _c(s, o): return o if isinstance(o, Lin) else NotImplemented
    def __add__(s, o): return Lin({k: s.co.get(k,0)+o.co.get(k,0) for k in {*s.co,*o.co}}, s.val+o.val)
    def __sub__(s, o): return s + o*(-1)
    def __mul__(s, k): return Lin({a: b*k for a, b in s.co.items()}, s.val*k)
    __rmul__ = __mul__
    def __truediv__(s, k): return s * F(1, k)
    def __abs__(s): return s if s.val >= 0 else s*(-1)
    def __lt__(s, o): return s.val < o.val
    def key(s): return tuple(sorted((a, b) for a, b in s.co.items() if b))

def X(a, b): return (a+b)/2 if a < b else abs(a-b)/2

def nodes_of(row):
    """list of (name, parent name); p is '_p'"""
    out = []
    def go(n, par):
        out.append((n[0], par)); [go(c, n[0]) for c in n[1]]
    for c in row['v'][1]: go(c, 'v')
    for c in row['p'][1]: go(c, '_p')
    return out

def evaluate(defs, env):
    todo = dict(defs)
    while todo:
        prog = False
        for k, e in list(todo.items()):
            names = set(re.findall(r'\b[a-z]\d?\b', e))
            if all(n in env for n in names):
                env[k] = eval(e, {'X': X, 'abs': abs}, env); del todo[k]; prog = True
        if not prog: raise ValueError('cannot resolve %r' % todo)
    return env

def setup(row):
    defs = parse_defs(row['nums'])
    nd = nodes_of(row)
    names = [n for n, _ in nd]
    assert sorted(names) == sorted(defs), (row['place'], row['unit'], names, list(defs))
    assert len(set(names)) == len(names)
    free = sorted({t for e in defs.values() for t in re.findall(r'\b[a-z]\d?\b', e)} - set(names) - {'N'})
    assert set(free) <= {'x', 'y', 'q'}, free
    return defs, nd, free

def attempt(defs, nd, free, N, vals):
    env = {'N': F(N), **{k: F(v) for k, v in vals.items()}}
    evaluate(defs, env)
    num = {n: env[n] for n, _ in nd}; num['v'] = F(N); num['_p'] = F(0)
    labels = [num['v']] + [num[n] for n, _ in nd]
    if any(x.denominator != 1 or not 0 < x <= N for x in labels): return None
    lens = [F(N)] + [abs(num[n]-num[p]) for n, p in nd]
    if len(set(labels)) != len(labels) or sorted(labels) != sorted(lens): return None
    gap = min(abs(a-b) for i, a in enumerate(labels+[F(0)]) for b in (labels+[F(0)])[i+1:])
    if gap < N/1000: return None
    return env

def symbolic(defs, nd, N, vals):
    env = {'N': Lin({'N': F(1)}, F(N)), **{k: Lin({k: F(1)}, F(v)) for k, v in vals.items()}}
    evaluate(defs, env)
    num = {n: env[n] for n, _ in nd}; num['v'] = env['N']; num['_p'] = Lin({}, F(0))
    labels = [num['v'].key()] + [num[n].key() for n, _ in nd]
    lens = [num['v'].key()] + [abs(num[n]-num[p]).key() for n, p in nd]
    return sorted(labels) == sorted(lens) and len(set(labels)) == len(labels)

def main():
    rng = random.Random(1)
    bad = []; R = rows()
    print('rows:', len(R), ' odd', sum(r['mod']=='odd' for r in R), ' 2mod4', sum(r['mod']=='two' for r in R))
    for i, row in enumerate(R):
        defs, nd, free = setup(row)
        res = [r for r in range(48) if (r % 2 == 1 if row['mod'] == 'odd' else r % 4 == 2)]
        ufree = row['place'].endswith('u free')
        for r in res:
            N = 48*2000 + r
            for T in range(600000):
                vals = {k: rng.randrange(1, N) for k in free}
                if T % 2:   # bias to multiples of 12 plus small offsets
                    vals = {k: (v//24)*24 + rng.choice((0,0,2,4,6,8,12,16,18,20)) for k, v in vals.items()}
                env = attempt(defs, nd, free, N, vals)
                if env and (not ufree or env['u'] < env['c'] - N/1000):
                    if not symbolic(defs, nd, N, vals): bad.append((i, row['place'], row['unit'], r, 'symbolic'))
                    break
            else:
                bad.append((i, row['mod'], row['place'], row['unit'], r, 'no witness'))
                break
    for b in bad: print('FAIL', b)
    print('row failures:', len(bad))

if __name__ == '__main__': main()
