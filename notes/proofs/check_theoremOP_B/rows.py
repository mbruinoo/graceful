"""The table of 82 rows in theoremZ_B.md, read by a parser of its own. Each row: identity as linear forms, witness, sizes.
   python3 rows.py            checks all rows
   python3 rows.py R16 R17    prints, for these rows, which number each length is"""
import re, sys
from fractions import Fraction as Q
from pathlib import Path

VARS = 'Nyxq'
TABLE = Path(__file__).resolve().parents[1] / 'theoremZ_B.md'


def lin(s, env):
    """a linear form as a 4-tuple over N, y, x, q; env: names already known"""
    s = s.strip().replace('·', '*').replace('−', '-')
    s = re.sub(r'(?<![\w/])(\d+)\*?(?=[A-Za-z(])', r'\1*', s)
    pos = 0
    toks = re.findall(r'\d+|[A-Za-z]\w*|[-+*/()]', s)
    def expr():
        nonlocal pos
        sign = 1
        if toks[pos] == '-': sign = -1; pos += 1
        a = tuple(sign*c for c in term())
        while pos < len(toks) and toks[pos] in '+-':
            o = 1 if toks[pos] == '+' else -1; pos += 1
            b = term(); a = tuple(u + o*w for u, w in zip(a, b))
        return a
    def term():
        nonlocal pos
        if toks[pos].isdigit():
            k = Q(int(toks[pos])); pos += 1
            assert toks[pos] == '*'; pos += 1
            a = tuple(k*c for c in atom())
        else: a = atom()
        while pos < len(toks) and toks[pos] == '/':
            k = int(toks[pos+1]); pos += 2; a = tuple(c/k for c in a)
        return a
    def atom():
        nonlocal pos
        t = toks[pos]; pos += 1
        if t == '(':
            a = expr(); assert toks[pos] == ')'; pos += 1; return a
        return env[t]
    a = expr(); assert pos == len(toks), s
    return a


def shape(s):
    par, order = {}, []
    stack, last = ['p'], None
    for t in re.findall(r'\w+|[()]', s):
        if t == '(':
            stack.append(last)
        elif t == ')': stack.pop()
        elif t == 'p' : last = 'p'
        else:
            par[t] = stack[-1]; last = t
            if t != 'v': order.append(t)
    return par, order


def read():
    rows = {}
    for line in TABLE.read_text().splitlines():
        if not re.match(r'\| R\d+ \|', line): continue
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        par, order = shape(c[2].strip('`'))
        unit = {v: tuple(Q(int(v == w)) for w in VARS) for v in VARS}
        todo = [t.split('=') for t in c[3].split(',')]
        env = dict(unit); env.update(v=unit['N'], p=(Q(0),)*4)
        while todo:
            n, e = todo.pop(0)
            names = set(re.findall(r'[A-Za-z]\w*', e))
            if names <= set(env): env[n.strip()] = lin(e, env)
            else: todo.append([n, e])
        wit = {'N': Q(1), 'y': Q(0), 'x': Q(0), 'q': Q(0)}
        for t in c[5].split(','):
            k, e = t.split('='); wit[k.strip()] = Q(e.strip())
        cong = [(a, lin(b, {**unit, '1': 0}) if re.search('N', b) and not re.search(r'\+', b) else None, b, int(m))
                for a, b, m in re.findall(r'(\w) ≡ ([^(]+) \(mod (\d+)\)', c[6])]
        rows[c[0]] = dict(id=c[0], cls=c[1], par=par, order=order, num={n: env[n] for n in order + ['v', 'p']},
                          lens=[lin(t, unit) for t in c[4].split(',')], wit=wit, cong=[(a, b.strip(), m) for a, _, b, m in cong])
    return rows


def at(f, pt): return sum(a*pt[v] for a, v in zip(f, VARS))


def residue(b, N):
    m = re.fullmatch(r'(\d*)N?(?:\+(\d+))?', b) if 'N' in b else None
    if m: return (int(m.group(1) or 1))*N + int(m.group(2) or 0)
    return int(b)


def check(r):
    num, par, wit = r['num'], r['par'], r['wit']
    lens = []
    for n in r['order']:
        d = tuple(a-b for a, b in zip(num[n], num[par[n]]))
        if at(d, wit) < 0: d = tuple(-a for a in d)
        assert at(d, wit) > 0
        lens.append(d)
    assert lens == r['lens'], r['id']
    mine = [num[n] for n in r['order']]
    assert sorted(lens) == sorted(mine), (r['id'], 'numbers and lengths')
    w = sorted(at(f, wit) for f in mine) + [Q(1)]
    assert all(a < b for a, b in zip(w, w[1:])) and w[0] > 0
    return w[0]


def show(r):
    num = r['num']; name = {num[n]: n for n in r['order']}
    def s(f):
        t = ''
        for a, v in zip(f, VARS):
            if a: t += ('+' if a > 0 else '−') + ('' if abs(a) == 1 else str(abs(a))+'·') + v
        return t.lstrip('+')
    out = []
    for n, d in zip(r['order'], r['lens']):
        out.append(f"{r['par'][n]}–{n}: {name[d]}")
    return f"{r['id']}: " + ', '.join(out)


if __name__ == '__main__':
    R = read(); assert list(R) == [f'R{i}' for i in range(1, 83)]
    if len(sys.argv) > 1:
        for k in sys.argv[1:]: check(R[k]); print(show(R[k]))
    else:
        low = {k: check(r) for k, r in R.items()}
        k = min(low, key=low.get)
        for r in R.values():                  # whole numbers in every residue class of N
            for N in range(1, 97):
                if (N % 2 == 1) if r['cls'].startswith('odd') else (N % 4 == 2):
                    pt = {'N': N, 'y': 0, 'x': 0, 'q': 0}
                    for a, b, m in r['cong']: pt[a] = residue(b, N)
                    assert all(at(f, pt).denominator == 1 for f in r['num'].values()), (r['id'], N)
        print(f'rows: {len(R)} hold; smallest share of N in a witness: {k} {low[k]} = {float(low[k]):.4f}')
