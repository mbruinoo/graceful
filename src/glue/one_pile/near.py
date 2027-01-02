#!/usr/bin/env python3
"""v next to p (Theorem 1 of notes/zero_one_pile.md): (a) the 82 rows of Theorem Z (notes/proofs/theoremZ_B.md section 7) with an even number of
pure branches hung at every node of the row; (b) the all-even case, v on M+1, c on -1, N = M+2 odd, as in section 4 there, with large even branches."""
import re, random, sys, os
from fractions import Fraction as Q
from close import Closer, Clash, Fail
from far import test
HERE = os.path.dirname(os.path.abspath(__file__))
def parse(sh):
    par = {'p': None, 'v': 'p'}; st = ['p']; last = None
    for t in re.findall(r'[a-z]\w*|[()]', sh):
        if t == '(': st.append(last)
        elif t == ')': st.pop()
        else:
            if t not in ('p', 'v'): par[t] = st[-1]
            last = t
            if t == 'p': st = ['p']
            if t == 'v': st = ['p']
    return par
def table():
    for l in open(os.path.join(HERE, '../../../notes/proofs/theoremZ_B.md')):
        c = [x.strip() for x in l.split('|')]
        if len(c) > 8 and re.fullmatch(r'R\d+', c[1]): yield c[1], c[2], c[3].strip('`'), c[4], c[6], c[7]
def expr(e, env): return eval(re.sub(r'(?<!\w)(\d+)', r'Q(\1)', e.replace('·', '*')), {'Q': Q}, env)
def pure(k, rnd, u, size):
    """hang an even number of pure branches at u, about size nodes"""
    nodes = [u]
    while size > 0:
        w = rnd.choice(nodes[-rnd.choice((2, 5, 40)):])
        for _ in 'ab': k.append([]); k[w].append(len(k)-1); nodes.append(len(k)-1)
        size -= 2
def row(c, N, rnd):
    name, cls, sh, nums, wit, res = c; par = parse(sh); names = [x for x in par if x != 'p']; idx = {'p': 0}; k = [[]]
    for x in names: k.append([]); idx[x] = len(k)-1
    for x in names: k[idx[par[x]]].append(idx[x])
    env = {'N': Q(N), 'v': Q(N)}
    for p in wit.split(','):
        a, b = p.split('='); g = int(N*Q(b.strip())); g -= rnd.randrange(N >> 12); env[a.strip()] = g
    done = {x: False for x in env}
    for m in re.finditer(r'(\w+) ≡ (N\+\d+|\d+) \(mod (\d+)\)', res):
        a, b, q = m.groups(); q = int(q); b = int(expr(b, {'N': Q(N)})); env[a] += (b-env[a]) % q
    env = {a: Q(b) for a, b in env.items()}; todo = [x.split('=') for x in nums.split(', ')]
    while todo:
        rest = []
        for a, e in todo:
            try: env[a.strip()] = expr(e, env)
            except NameError: rest.append((a, e))
        assert len(rest) < len(todo), (name, rest); todo = rest
    for x in names:
        if env[x].denominator != 1: return None
    sk = {x: list(k[idx[x]]) for x in names}
    for x in names:
        if rnd.random() < .6: pure(k, rnd, idx[x], rnd.randrange(2, 30))
    s = Closer(k, rnd); s.later = []; s.f[0] = 0; s.used.add(0)
    for x in names: s.put(idx[x], int(env[x]))
    for x in names: s.heads(idx[x], [w for w in k[idx[x]] if w not in sk[x]])
    return k, s.f, [0, idx['v']]
def evens(rnd):
    """every node but p and v even; v odd, no leaf at v; not two stars joined at v"""
    k = [[], []]; k[0].append(1)
    for _ in range(rnd.choice((1, 1, 1, 3, 5))): k.append([]); u = len(k)-1; k[1].append(u); pure(k, rnd, u, rnd.choice((2, 4, 10, 40)))
    for _ in range(rnd.choice((0, 0, 1, 2))): k.append([]); u = len(k)-1; k[0].append(u); pure(k, rnd, u, rnd.choice((2, 4, 30)))
    return k
class E(Closer):
    def neg(s, u, x): s.f[u] = x; s.used.add(x)
    def build(s, N):
        k = s.k; M = N-2; s.later = []; s.f[0] = 0; s.used.add(0); V = k[1]; s.put(1, M+1); c = V[0]; s.neg(c, -1); K = list(k[c]); t = len(K)//2; rest = V[1:]; P = k[0][1:]
        cand = rest or P
        if cand:
            e = cand[0]; y = s.pick(M*55//100, M*65//100); s.put(e, y); x = s.pick(M//10, M*15//100); w = y-x-t
            if rest: s.put(rest[1], M+1-y); s.heads(rest[1], k[rest[1]]); s.heads(1, rest[2:])
            for q in (P if rest else P[1:]): s.put(q, s.pick(M//5, M//2)); s.heads(q, k[q])
            for i in range(t): s.put(K[i], x+i); s.put(K[t+i], w+i)
            a, b = k[e][:2]; s.put(a, x+t); s.put(b, w+t); s.heads(a, k[a]); s.heads(b, k[b]); s.heads(e, k[e][2:])
            for q in K: s.heads(q, k[q])
        else:
            g = next(q for q in K if k[q]); G = s.pick(M*3//10, M*4//10); o = [q for q in K if q != g]; s.put(g, G)
            for q, x in zip(o, [i for i in range(G-t, G+t) if i != G]): s.put(q, x)
            f, h = sorted(k[g], key=lambda q: -len(k[q]))[:2]; s.put(f, G+t); s.put(h, t); A = list(k[f]); B = list(k[h])
            while B:
                z = s.pick(M//10, M*15//100); H = G+t
                for q, x in ((B.pop(), z), (B.pop(), H-z+t), (A.pop(), z-t), (A.pop(), H-z)): s.put(q, x); s.heads(q, k[q])
            s.heads(f, A); s.heads(g, [q for q in k[g] if q not in (f, h)])
            for q in o: s.heads(q, k[q])
if __name__ == '__main__':
    rnd = random.Random(int(sys.argv[2])); T = int(sys.argv[1]); ok = 0; used = set()
    for c in table():
        for r in range(8):
            for _ in range(T):
                N = (rnd.getrandbits(3000) | 1 << 3000)//8*8+r
                for t in range(6):
                    try: z = row(c, N, rnd); break
                    except Clash: z = 'clash'
                assert z != 'clash', c[0]
                if z is None: continue
                assert test(z[0], z[1], z[2], N), (c[0], r); ok += 1; used.add((c[0]))
    print('rows with pure branches hung on: built and tested', ok, 'rows used', len(used))
    ok = 0
    for _ in range(40*T):
        k = evens(rnd)
        if len(k[1]) == 1 and len(k[0]) == 1 and not any(k[q] for q in k[k[1][0]]): continue
        N = rnd.getrandbits(3000) | 1 << 3000 | 1
        for t in range(6):
            s = E(k, rnd)
            try: s.build(N); break
            except Clash: s = None
        assert s and test(k, s.f, [0, 1], N), k; ok += 1
    print('all nodes even, N odd: built and tested', ok)
