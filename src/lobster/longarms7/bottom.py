# bottom.py: LONG_ARMS_7.md section 3. Is there, for all three stretches s, a, b (sum 1, each >= 0.1), a rough
# labelling in which s is one block, LOWEST on the line, with the end next to the junction u at its top?  Then the far
# end of s can be put on every place of that block.  Blocks: s, u (just above s), a, and b cut in b1 b2, or uncut.
# Only the lengths a, s vary (a <= b by naming).  For a fixed type the conditions are linear, so a triangle of (a, s)
# whose three corners a type handles is handled throughout.  usage: python3 bottom.py
import itertools, json, time, numpy as np
from scipy.optimize import linprog
MU = 0.01                                           # every free end at least this far inside its block
LOW = 0.06                                          # the lowest block (the far part of s) is at least this long
def types(cuts):
    """cuts: which of the stretches s, a, b are cut in two. Piece 1 of each is next to u; s1 is replaced below: the
    piece of s holding the far end, s0, is the lowest block; if s is cut, s2 is its piece next to u."""
    near = 's2' if cuts[0] else 's0'
    edges = [(('u',0),(near,1))] + ([(('s2',0),('s0',1))] if cuts[0] else [])
    blocks = ['u'] + (['s2'] if cuts[0] else [])
    pins = {}
    both = [(0,0),(0,1),(1,0),(1,1)]
    if cuts[0]: pins['s2'] = both
    for name, cut in (('a', cuts[1]), ('b', cuts[2])):
        if cut:
            edges += [(('u',0),(name+'1',0)), ((name+'1',1),(name+'2',0))]; blocks += [name+'1', name+'2']
            pins[name+'1'] = both; pins[name+'2'] = [(0,0),(0,1),(1,0)]
        else:
            edges += [(('u',0),(name,0))]; blocks += [name]; pins[name] = [(0,0),(0,1),(1,0)]
    for order in itertools.permutations(blocks):
        for lv in itertools.permutations(range(len(edges))):
            line = ('s0',) + order
            where = {b: i for i, b in enumerate(line)}
            if any(not min(where[x[0]], where[y[0]]) <= lv[e] < max(where[x[0]], where[y[0]]) for e, (x, y) in enumerate(edges)):
                continue
            for pn in itertools.product(*[pins[b] for b in blocks if b != 'u']):
                yield (cuts, order, lv, dict(zip([b for b in blocks if b != 'u'], pn)), edges)
def solve(T, a, s):
    cuts, order, lv, pin, edges = T
    b = 1 - a - s; free_len = [n for n, c in (('s0', cuts[0]), ('a1', cuts[1]), ('b1', cuts[2])) if c]
    nl = len(free_len); nv = nl + len(edges)        # variables: the free piece lengths, half-distance h per edge
    def c(k): v = np.zeros(nv + 1); v[-1] = k; return v
    def var(i): v = np.zeros(nv + 1); v[i] = 1; return v
    ln = {'u': c(0)}
    for name, total, cut, p, q in (('s', s, cuts[0], 's0', 's2'), ('a', a, cuts[1], 'a1', 'a2'), ('b', b, cuts[2], 'b1', 'b2')):
        if cut: ln[p] = var(free_len.index(p)); ln[q] = c(total) - ln[p]
        else: ln['s0' if name == 's' else name] = c(total)
    line = ('s0',) + order
    lo, x = {}, c(0)
    for blk in line: lo[blk] = x; x = x + ln[blk]
    ub, eq = [], []                                 # rows r with r.(vars,1) <= 0 or = 0
    ub.append(c(LOW) - ln['s0'])
    for name in free_len: ub += [c(MU) - ln[name], c(MU) - ln[{'s0': 's2', 'a1': 'a2', 'b1': 'b2'}[name]]]
    for e, ((x1, e1), (x2, e2)) in enumerate(edges):
        if line.index(x1) > line.index(x2): x1, e1, x2, e2 = x2, e2, x1, e1
        k = lv[e]
        m = lo[line[k]] + ln[line[k]]; h = var(nl + e); free = 0
        for blk, end, p in ((x1, e1, m - h), (x2, e2, m + h)):
            if blk == 'u': eq.append(p - lo['u']); continue
            if blk == 's0':                         # linked end of the lowest block: pinned at its top
                eq.append(p - ln['s0']); continue
            if pin[blk][0] == end: eq.append(p - lo[blk] - (ln[blk] if pin[blk][1] else 0*ln[blk]))
            else:
                free += 1; ub += [lo[blk] + c(MU) - p, p - lo[blk] - ln[blk] + c(MU)]
        if free == 2: return None
        if not free: eq.append(h)
    A = np.array(ub); E = np.array(eq)
    r = linprog(np.zeros(nv), A_ub=A[:, :-1], b_ub=-A[:, -1], A_eq=E[:, :-1], b_eq=-E[:, -1],
                bounds=[(0, 1)]*nv, method='highs')
    return r.x if r.status == 0 else None
def cover(d=0.1, limit=500):
    lists = [list(types(c)) for c in ((0,0,0),(0,0,1),(0,1,0),(1,0,0),(1,0,1),(1,1,0),(0,1,1))]
    all_types = [T for L in lists for T in L]; used = []; cache = {}
    def ok(i, p):
        if (i, p) not in cache: cache[(i, p)] = solve(all_types[i], *p) is not None
        return cache[(i, p)]
    region = [(d, d), ((1-d)/2, d), (d, 1-2*d)]     # in (a, s): d <= s, d <= a <= (1-s)/2
    todo = [(region, 0)]; leaves = []; stuck = []; start = time.time()
    while todo and time.time() - start < limit:
        V, depth = todo.pop()
        hit = next((i for i in used if all(ok(i, p) for p in V)), None)
        if hit is None and depth >= 2:
            mid = tuple(float(x) for x in np.round(np.mean(V, axis=0), 8))
            if not any(all(ok(i, p) for p in [mid] + V[:1]) for i in used):
                hit = next((i for i in range(len(all_types)) if ok(i, mid) and sum(ok(i, p) for p in V) >= 2), None)
                if hit is not None: used.append(hit)
                hit = hit if hit is not None and all(ok(hit, p) for p in V) else None
        if hit is not None: leaves.append((V, hit)); continue
        if depth >= 14: stuck.append(V); continue
        e = max(itertools.combinations(range(3), 2), key=lambda e: np.hypot(*np.subtract(V[e[0]], V[e[1]])))
        m = tuple(float(x) for x in np.round(np.add(V[e[0]], V[e[1]])/2, 10))
        for k in e: W = list(V); W[k] = m; todo.append((W, depth+1))
    return all_types, used, leaves, stuck, todo
if __name__ == '__main__':
    T, used, leaves, stuck, todo = cover()
    area = lambda V: abs(np.linalg.det(np.array([np.subtract(V[1], V[0]), np.subtract(V[2], V[0])])))/2
    whole = area([(0.1, 0.1), (0.45, 0.1), (0.1, 0.8)])
    print('%d cells, %d types, %d stuck, %d left; covered %.6f of the region' %
          (len(leaves), len({i for _, i in leaves}), len(stuck), len(todo), sum(area(V) for V, _ in leaves)/whole))
    ids = sorted({i for _, i in leaves})
    json.dump({'types': [[T[i][0], T[i][1], T[i][2], T[i][3], T[i][4]] for i in ids],
               'leaves': [[V, ids.index(i)] for V, i in leaves]}, open('bottom.json', 'w'), separators=(',', ':'))
    if stuck: print('stuck at', stuck[:3])
