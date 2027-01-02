"""The 46 rows used by theoremOP_B.md, section 6. Written from the tables in theoremZ_B.md section 7 and theoremOP_B.md
section 6; neither rows.py was opened. Everything is exact (fractions, linear forms in N, y, x, q).
For each row: lengths = numbers as sets of linear forms; order at the witness; smallest share; whole numbers and a
complete graceful labelling with the pile, for every class of N mod 48; and the printed list of section 6."""
import re, sys, itertools
from fractions import Fraction as Q
from pathlib import Path
P = Path(__file__).resolve().parent.parent
V = 'Nyxq'
class L(tuple):
    def __add__(s, o): return L(a+b for a, b in zip(s, lin(o)))
    def __sub__(s, o): return L(a-b for a, b in zip(s, lin(o)))
    def __mul__(s, k): return L(a*k for a in s)
    __rmul__ = __mul__
    def __truediv__(s, k): return L(Q(a)/k for a in s)
    def __neg__(s): return L(-a for a in s)
    def at(s, v): return sum(a*b for a, b in zip(s, v))
def lin(o): return o if isinstance(o, L) else (_ for _ in ()).throw(ValueError(o))
B = {c: L(Q(i == j) for j in range(4)) for i, c in enumerate(V)}
def ev(e, env): return eval(e.replace('·', '*'), {'__builtins__': {}}, env)
def shape(t):
    par, st, last, order = {'v': 'p'}, ['p'], None, []
    for tok in re.findall(r'[a-z]\d?|[()]', t):
        if tok == '(': st.append(last)
        elif tok == ')': st.pop()
        else:
            last = tok
            if tok not in 'vp': par[tok] = st[-1]; order.append(tok)
    return par, order
def rows():
    for line in (P/'theoremZ_B.md').read_text().split('\n'):
        if re.match(r'\| R\d+ \|', line):
            yield [c.strip() for c in line.strip('|\n ').split('|')]
txt = (P/'theoremOP_B.md').read_text()
used = {f'R{m}' for m in re.findall(r'\bR(\d+)\b', txt.split('| core |')[1].split('*Why the table')[0])}
printed = dict(re.findall(r'(R\d+) `([^`]*)`', txt.split('## 6.')[1].split('## 7.')[0]))
SEL = None if sys.argv[1:] == ['all'] else used
def main():
    low, n, lab = Q(1), 0, 0
    for id_, cls, sh, nums, lens, wit, res in rows():
        if SEL is not None and id_ not in SEL: continue
        n += 1
        par, order = shape(sh.strip('`'))
        env = dict(B)
        for a in nums.split(', '):
            k, e = a.split('='); env[k] = ev(e, env)
        g = {k: env[k] for k in order}; g['v'] = B['N']; g['p'] = L([Q(0)]*4)
        w = [Q(1), Q(0), Q(0), Q(0)]
        for a in wit.split(', '): k, e = a.split('='); w[V.index(k)] = Q(e)
        d = {}
        for k in order:
            f = g[k]-g[par[k]]; s = f.at(w); assert s != 0, (id_, k); d[k] = f if s > 0 else -f
        assert sorted(d.values()) == sorted(g[k] for k in order), (id_, 'sets')
        assert [d[k] for k in order] == [ev(e, B) for e in lens.split(', ')], (id_, 'lengths column')
        vals = [g[k].at(w) for k in order]
        assert len(set(vals)) == len(vals) and 0 < min(vals) and max(vals) < 1, (id_, 'witness')
        low = min(low, *vals)
        who = {g[k]: k for k in order}
        mine = [who[d[k]] for k in order]
        if id_ in printed: assert sorted(mine) == sorted(printed[id_].split()), id_
        else: assert SEL is None
        same = id_ in printed and mine == printed[id_].split()
        # residues: every class of N mod 48 belonging to the row
        cong = {}
        if res != 'none':
            for r in res.split('; '):
                v, a, b = re.match(r'(\w) ≡ (.+) \(mod (\d+)\)', r).groups(); cong[v] = (a.replace('2N', '2*N'), int(b))
        for k in order:                      # a step of the modulus changes every number by a whole number
            for v, (a, m) in {**{u: ('0', 1) for u in 'yxq'}, **cong}.items():
                assert (g[k][V.index(v)]*m).denominator == 1, (id_, k, 'step')
        for N in range(48*400, 48*401):
            if (N % 2 == 0 if cls.startswith('odd') else N % 4 != 2): continue
            free = [v for v in 'yxq' if w[V.index(v)]]
            def cand(v):
                a, m = cong.get(v, ('0', 1)); r = eval(a, {'N': N}) % m
                c = int(w[V.index(v)]*N); return [c+i for i in range(-60, 61) if (c+i-r) % m == 0]
            for pt in itertools.product(*map(cand, free)):
                full = [Q(N)]+[Q(pt[free.index(v)]) if v in free else Q(0) for v in 'yxq']
                num = {k: g[k].at(full) for k in g}
                assert all(x.denominator == 1 for x in num.values()), (id_, N, 'not whole')
                num = {k: int(x) for k, x in num.items()}
                if len(set(num.values())) < len(num) : continue
                pile = set(range(N+1))-set(num.values())
                ed = [abs(num[k]-num[par[k]]) for k in par]+list(pile)
                assert sorted(ed) == list(range(1, N+1)), (id_, N); lab += 1; break
            else: raise AssertionError((id_, N, 'no labelling'))
        if '-v' in sys.argv: print(id_, sh, ' '.join(mine), '' if same else '(printed in another order)')
    print(f'{n} rows hold; smallest share at the witnesses {low}; {lab} complete labellings with pile; printed lists agree')
if __name__ == "__main__": main()
