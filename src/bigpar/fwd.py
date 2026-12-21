# fwd.py J a b [c ..]: second, separate check of the leg trees: v on slot 0 with J spares and bare legs of a, b, .. edges. From the definition only: from the edge up, put one leaf,
# or two leaves on old dots when neither goes in alone, into every pair of slots, keep a line iff its lengths are 1..m-1. Counts final lines and which tips peel last.
# With H as first argument: python3 fwd.py H "(brackets)" for any rooted tree. Two spares/equal branches are kept apart by name and lines are compared as sets of brackets.
import sys, time
def tree(J, legs):
    P = [-1] + [0] * J
    for a in legs:
        P.append(0)
        for _ in range(a - 1): P.append(len(P) - 1)
    return P
def parse(t):
    P = []; st = []
    for ch in t:
        if ch == '(': P.append(st[-1] if st else -1); st.append(len(P) - 1)
        else: st.pop()
    return P
def run(P):
    n = len(P); kids = [[y for y in range(n) if P[y] == x] for x in range(n)]
    cl = {}; nm = lambda x: cl.setdefault(tuple(sorted(nm(y) for y in kids[x])), len(cl)); C = [nm(x) for x in range(n)]
    def grac(o):
        pos = {x: i for i, x in enumerate(o)}; s = 0
        for x in o:
            if x:
                b = 1 << abs(pos[x] - pos[P[x]])
                if s & b: return False
                s |= b
        return s == (1 << len(o)) - 2
    def canon(o):                                  # rename: a line up to symmetry of the tree = the bracket set
        pos = {x: i for i, x in enumerate(o)}; return tuple(sorted(tuple(sorted((pos[x], pos[P[x]]))) for x in o if x))
    def nxt(o, skip=()):                           # missing children of placed dots, one of each kind per parent
        s = set(o) | set(skip); r = []
        for x in o:
            k = set()
            for y in kids[x]:
                if y not in s and C[y] not in k: k.add(C[y]); r.append(y)
        return r
    LV = [dict() for _ in range(n + 3)]
    for y in nxt((0,)): LV[2][canon((0, y))] = (0, y)
    # canon forgets which missing branches are left when branches of different length start alike, so the key also holds the subtree kinds of the placed dots
    key = lambda o: (canon(o), tuple(C[x] for x in o))
    LV[2] = {key(o): o for o in LV[2].values()}; back = {}
    for y in nxt((0,)): LV[2][key((0, y))] = (0, y)
    for m in range(2, n):
        for o in list(LV[m].values()):
            one = set()
            for y in nxt(o):
                for g in range(1, m + 1):
                    q = o[:g] + (y,) + o[g:]
                    if grac(q): LV[m + 1].setdefault(key(q), q)
            if m + 2 <= n:
                # two leaves on old dots: old brackets must stay different, which leaves two lengths; try the slots at those distances
                pos = {x: i for i, x in enumerate(o)}; ed = [tuple(sorted((pos[x], pos[P[x]]))) for x in o if x]
                for g in range(1, m + 1):
                    for h in range(g, m + 1):      # gaps g <= h: new slots g and h + 1
                        up = lambda i: i + (i >= g) + (i >= h); u = {up(b) - up(a) for a, b in ed}
                        if len(u) < m - 1: continue
                        w = tuple(None if 0 else x for x in o); base = o[:g] + ('A',) + o[g:h] + ('B',) + o[h:]; e, f = [d for d in range(1, m + 2) if d not in u]
                        for d1, d2 in ((e, f), (f, e)):
                            for p1 in (g - d1, g + d1):
                                for p2 in (h + 1 - d2, h + 1 + d2):
                                    if not (0 <= p1 < m + 2 and 0 <= p2 < m + 2) or base[p1] in ('A', 'B') or base[p2] in ('A', 'B'): continue
                                    x, z = base[p1], base[p2]
                                    for y in nxt((x,), o[0:0] + o):
                                        for t in nxt((z,), o + (y,)):
                                            q = tuple(y if c == 'A' else t if c == 'B' else c for c in base)
                                            assert grac(q); LV[m + 2].setdefault(key(q), q)
    par = set(P); tips = [y for y in range(1, n) if y not in par and P[y]]; seen = {canon(o): o for o in LV[n].values()}; keys = [set(canon(o) for o in L.values()) for L in LV]
    path = [None] * n
    for x in range(n): path[x] = (path[P[x]] if x else ()) + (C[x],)
    tot = set(path[y] for y in tips); last = set(); uni = 0; show = []
    for o in seen.values():
        lf = [y for y in range(1, n) if y not in par]; cut = lambda S: tuple(x for x in o if x not in S); one = [y for y in lf if grac(cut((y,)))]
        ok = {y for y in one if canon(cut((y,))) in keys[n - 1]}
        for i, y in enumerate(lf):
            for z in lf[:i]:
                if y not in one and z not in one and grac(cut((y, z))) and canon(cut((y, z))) in keys[n - 2]: ok |= {y, z}
        s = {path[y] for y in ok if P[y]}; last |= s; uni += s == tot; show.append((canon(o), len(s)))
    print('dots', n, 'lines', len(seen), 'universal', uni, 'leaf classes', len(tot), 'classes that can be last', len(last), 'largest level', max(map(len, LV)))
    return show
if __name__ == '__main__':
    t0 = time.time(); P = parse(sys.argv[2].replace(' ', '')) if sys.argv[1] == 'H' else tree(int(sys.argv[1]), list(map(int, sys.argv[2:]))); r = run(P)
    if len(r) <= 3:
        for l, k in r: print('  line', ' '.join('%d-%d' % e for e in l), 'classes served', k)
    print('  %.0f s' % (time.time() - t0))
