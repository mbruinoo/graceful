"""Reader B's own check of Theorem Z: linear forms, shapes, and the row table read from theoremZ_B.md."""
import re, os
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
PROOF = os.path.join(HERE, '..', 'theoremZ_B.md')
VARS = ('N', 'y', 'x', 'q')

class L:
    """linear form in N, y, x, q with rational coefficients"""
    def __init__(s, c=None): s.c = tuple(c) if c else (F(0),)*4
    @staticmethod
    def var(n): return L([F(int(v == n)) for v in VARS])
    def __add__(s, o): return L([a+b for a, b in zip(s.c, o.c)])
    def __sub__(s, o): return L([a-b for a, b in zip(s.c, o.c)])
    def scale(s, k): return L([a*k for a in s.c])
    def at(s, pt): return sum(a*pt[v] for a, v in zip(s.c, VARS))
    def __eq__(s, o): return s.c == o.c
    def __hash__(s): return hash(s.c)

def parse_formula(text, env):
    toks = re.findall(r'\d+|[a-zA-Z]\d?|[-+*/()·]', text.replace(' ', ''))
    pos = [0]
    def peek(): return toks[pos[0]] if pos[0] < len(toks) else None
    def take():
        pos[0] += 1
        return toks[pos[0]-1]
    def atom():
        t = take()
        if t == '(':
            v = expr(); take(); return v
        if t == '-': return neg(atom())
        if t.isdigit(): return int(t)
        if t in env: return env[t]
        return L.var(t)
    def neg(v): return -v if isinstance(v, int) else v.scale(-1)
    def term():
        v = atom()
        while peek() in ('*', '·', '/'):
            op = take(); w = atom()
            if op == '/': v = v.scale(F(1, w))
            elif isinstance(v, int): v = w.scale(v)
            else: v = v.scale(w)
        return v
    def expr():
        v = term()
        while peek() in ('+', '-'):
            op = take(); w = term()
            v = v + w if op == '+' else v - w
        return v
    r = expr()
    assert pos[0] == len(toks), text
    return r

def parse_shape(text):
    """'v(c(z) l) p(e(f))' -> parent map {name: parent name}, p is the root"""
    toks = re.findall(r'[a-zA-Z]\d?|[()]', text)
    parent, stack, last = {}, ['p'], None
    for t in toks:
        if t == '(': stack.append(last)
        elif t == ')': stack.pop()
        else:
            if t == 'p': last = 'p'; continue
            assert t not in parent, text
            parent[t] = stack[-1]; last = t
    return parent

def canon(children, node):
    """canonical form of the subtree at node; v carries a mark"""
    return ('V' if node == 'v' else '') + '(' + ''.join(sorted(canon(children, c) for c in children.get(node, ()))) + ')'

def kids(parent):
    ch = {}
    for a, b in parent.items(): ch.setdefault(b, []).append(a)
    return ch

def read_rows():
    rows = []
    for line in open(PROOF, encoding='utf-8'):
        m = re.match(r'\| (R\d+) \| (.*?) \| `(.*?)` \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|\s*$', line)
        if not m: continue
        rid, cls, shape, nums, lens, wit, cong = m.groups()
        parent = parse_shape(shape)
        defs = dict(d.strip().split('=', 1) for d in re.split(r',(?![^()]*\))', nums))
        env = {'v': L.var('N')}
        todo = dict(defs)
        # formulas may use node names (e.g. z = c/2); resolve in dependency order
        while todo:
            done = []
            for name, f in todo.items():
                used = re.findall(r'[a-zA-Z]\d?', f)
                if any(u in parent and u not in env and not (u == name) and u not in ('y', 'x', 'q') for u in used): continue
                env[name] = parse_formula(f, env); done.append(name)
            assert done, (rid, todo)
            for n in done: del todo[n]
        forms = {n: env[n] for n in parent}
        order = [n for n in parent if n != 'v']
        lengths = [parse_formula(s.strip(), {}) for s in lens.split(',')]
        point = {'N': F(1)}
        for w in wit.split(','):
            k, val = w.split('=')
            point[k.strip()] = F(val.strip())
        for k in ('y', 'x', 'q'): point.setdefault(k, F(0))
        congs = []
        if cong.strip() != 'none':
            for s in cong.split(';'):
                mm = re.match(r'\s*([yxq]) ≡ (?:(\d*)N(?:\+(\d+))?|(\d+)) \(mod (\d+)\)\s*$', s)
                assert mm, (rid, s)
                a = 0 if mm[4] is not None else int(mm[2] or 1)
                congs.append((mm[1], a, int(mm[4] or mm[3] or 0), int(mm[5])))
        rows.append(dict(id=rid, cls=cls.strip(), parent=parent, forms=forms, order=order,
                         lengths=lengths, point=point, cong=congs))
    return rows

def row_class(cls):
    """'odd' or '2 mod 4'"""
    return 'odd' if cls.startswith('odd') else '2'
