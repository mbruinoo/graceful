# Independent rebuild of the R3, R4, F1 chains for T(a,b,L), L = 1 mod 3, from the write-up's text.
import sys
class Line:
    def __init__(self):
        self.slots = []; self.edges = []; self.steps = 0
    def pos(self, v): return self.slots.index(v)
    def graceful(self):
        n = len(self.slots); p = {v: i for i, v in enumerate(self.slots)}
        return sorted(abs(p[u] - p[v]) for u, v in self.edges) == list(range(1, n))
    def step(self, ins):
        """ins: list of (name, slot_in_new_line_or_callable, parent); one or two leaves; before and after must be graceful"""
        assert self.graceful() or len(self.slots) < 2
        for name, where, par in ins:
            s = where(self) if callable(where) else where
            self.slots.insert(s, name); self.edges.append((name, par))
        self.steps += 1
        if not self.graceful(): raise AssertionError('not graceful after step %d' % self.steps)
def core(M):
    """C1(M): path w=q0,p1..pM built by alternating end inserts from p_M, then A and B on slot 0 hung on w."""
    q = ['w'] + ['p%d' % i for i in range(1, M + 1)]
    ln = Line(); ln.slots = [q[M]]
    last = q[M]
    for i in range(M - 1, -1, -1):
        # new vertex q[i] hung on last (which is on an end), placed on the other end
        top = len(ln.slots) - 1
        s = 0 if ln.pos(last) == top else len(ln.slots)
        if len(ln.slots) == 1: s = 1
        ln.step([(q[i], s, last)]); last = q[i]
    if ln.pos('w') == 0: ln.slots.reverse()
    ln.step([('A', 0, 'w')]); ln.step([('B', 0, 'w')])
    T = M + 2
    want = ['B', 'A'] + [None] * (T - 1)
    for i in range(1, M + 1):
        want[2 + (i - 1) // 2 if i % 2 else T - i // 2] = q[i]
    want[T] = 'w'
    assert ln.slots == want, (ln.slots, want)
    return ln
def before(name):  # gap just before a named core dot (after any leaves already there)
    return lambda ln: ln.pos(name)
def target(a, b, L, swap=False):
    A, B = ('B', 'A') if swap else ('A', 'B')
    E = {frozenset(e) for e in [('A', 'w'), ('B', 'w'), ('w', 'p1')] + [('p%d' % i, 'p%d' % (i + 1)) for i in range(1, L)]}
    E |= {frozenset((A, 'x%d' % i)) for i in range(1, a + 1)} | {frozenset((B, 'y%d' % i)) for i in range(1, b + 1)}
    return E
def endy(ln, start, b):
    for i in range(start, b + 1):
        assert ln.pos('B') == 0
        ln.step([('y%d' % i, len(ln.slots), 'B')])
def R3(a, b, L):
    assert a <= b
    if L == 1:
        ln = core(1)
        for t in range(1, a + 1):
            ln.step([('x%d' % t, before('A'), 'A'), ('y%d' % t, before('w'), 'B')])
    else:
        ln = core(L); T = L + 2; cs = list(ln.slots)
        if L % 15 == 7:
            s = (L + 8) // 5; c = T - (2 * s - 4); yg, xg = cs[s], cs[c]
        elif L % 15 == 13:
            s = (L + 7) // 5; c = T - (2 * s - 3); xg, yg = cs[s], cs[c]
        else: raise ValueError
        for t in range(1, a + 1):
            ln.step([('y%d' % t, before(yg), 'B'), ('x%d' % t, before(xg), 'A')])
    endy(ln, a + 1, b); return ln
def R4(a, b, L):
    assert a % 2 == 0 and L % 15 == 1 and L >= 16
    ln = core(L); T = L + 2; cs = list(ln.slots)
    s = (L + 9) // 5; c = T - (2 * s - 4)
    for t in range(1, a // 2 + 1):
        ln.step([('x%d' % (2 * t - 1), before(cs[s]), 'A'), ('x%d' % (2 * t), before(cs[c]), 'A')])
    endy(ln, 1, b); return ln
def F1(a, b, L):
    h = (L - 1) // 3; d = (h + 1) // 2
    assert L % 3 == 1 and L >= 4 and a >= d and (a - d) % 2 == 0
    ln = core(L - 1); cs = list(ln.slots); s = h + 2
    for t in range(1, d + 1):
        ln.step([('x%d' % t, before(cs[s]), 'A')])
    # p_L immediately left of the x's (the x's are at the gap before core dot cs[s]); i.e. at slot s
    ln.step([('p%d' % L, s, 'p%d' % (L - 1))])
    k = d
    for u in range(1, (a - d) // 2 + 1):
        lo = ln.pos('p%d' % L) - (u - 1)               # leftmost dot of the word
        hi = ln.pos('p%d' % L) + (u - 1 + d) + 1        # first slot right of the word
        ln.step([('x%d' % (k + 2), hi, 'A'), ('x%d' % (k + 1), lo, 'A')])
        k += 2
    endy(ln, 1, b); return ln
def covered(a, b, L):
    """which family covers T(a,b,L) per the write-up; returns (family, swap) or None"""
    if L == 1 or L % 15 in (7, 13):
        return ('R3', a > b)
    if L % 15 == 1 and L >= 16 and (a % 2 == 0 or b % 2 == 0):
        return ('R4', a % 2 != 0)
    if L >= 4:
        h = (L - 1) // 3; d = (h + 1) // 2
        if a >= d and (a - d) % 2 == 0: return ('F1', False)
        if b >= d and (b - d) % 2 == 0: return ('F1', True)
    return None
def build(a, b, L):
    fam = covered(a, b, L)
    if fam is None: return None
    f, sw = fam
    aa, bb = (b, a) if sw else (a, b)
    if f == 'R3':
        aa, bb = min(a, b), max(a, b); sw = a > b
        ln = R3(aa, bb, L)
    elif f == 'R4': ln = R4(aa, bb, L)
    else: ln = F1(aa, bb, L)
    assert {frozenset(e) for e in ln.edges} == target(a, b, L, sw) if not sw else {frozenset(e) for e in ln.edges} == target(b, a, L)
    assert len(ln.slots) == a + b + L + 3
    return f
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'open':
        A, Lmax = int(sys.argv[2]), int(sys.argv[3])
        tot = cov = 0; fams = {}
        unc = []
        for L in range(1, Lmax + 1, 3):
            for a in range(1, A + 1):
                for b in range(1, A + 1):
                    if abs(a - b) in (0, 2): continue
                    tot += 1
                    f = build(a, b, L)
                    if f: cov += 1; fams[f] = fams.get(f, 0) + 1
                    else: unc.append((a, b, L))
        unc.sort(key=lambda t: (t[0] + t[1] + t[2], t))
        print('open triples', tot, 'covered and built', cov, fams, 'smallest uncovered', unc[:8])
    elif mode == 'all':
        # every family on its whole claimed range (not only open triples), a, b <= A, L <= Lmax
        A, Lmax = int(sys.argv[2]), int(sys.argv[3]); n = 0
        for L in range(1, Lmax + 1, 3):
            for a in range(0, A + 1):
                for b in range(0, A + 1):
                    if (L == 1 or L % 15 in (7, 13)) and a <= b: R3(a, b, L); n += 1
                    if L % 15 == 1 and L >= 16 and a % 2 == 0: R4(a, b, L); n += 1
                    if L >= 4:
                        h = (L - 1) // 3; d = (h + 1) // 2
                        if a >= d and (a - d) % 2 == 0: F1(a, b, L); n += 1
        print('chains built and checked:', n)
    elif mode == 'big':
        for f, a, b, L in [('R3', 60, 200, 307), ('R3', 150, 151, 313), ('R4', 120, 31, 301), ('F1', 110, 7, 301), ('F1', 53, 300, 199), ('F1', 1, 0, 4), ('F1', 3, 0, 7)]:
            ln = {'R3': R3, 'R4': R4, 'F1': F1}[f](a, b, L); print(f, a, b, L, 'dots', len(ln.slots), 'steps', ln.steps, 'ok')
