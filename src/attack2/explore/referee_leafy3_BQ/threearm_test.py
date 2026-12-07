"""BQ: execute the rules of Theorem 3A (S2R', S2R, T3, D-case) and Corollary 3S exactly as written in
leafy3/REPORT.md, for three-arm star skeletons.  Every insertion is checked from the definition
(m+1 lengths are exactly 1..m+1); the final tree is compared with the target by canonical form.
State: `order` = list of vertex ids by label; `edges` = list of id pairs.
"""
import sys, itertools

class Fail(Exception): pass

class St:
    def __init__(s, order, edges):
        s.order = list(order); s.edges = list(edges); s.cnt = 0
        s.check("seed")
    def lengths(s):
        pos = {v: i for i, v in enumerate(s.order)}
        return sorted(abs(pos[a] - pos[b]) for a, b in s.edges)
    def check(s, what):
        m = len(s.order) - 1
        if s.lengths() != list(range(1, m + 1)): raise Fail("not graceful after " + what)
        if len(s.edges) != m: raise Fail("edge count")
    def lab(s, v): return s.order.index(v)
    def insert(s, gap, target_id, name=None):
        s.cnt += 1
        nid = name or ("n%d" % s.cnt)
        s.order.insert(gap, nid)
        s.edges.append((nid, target_id))
        s.check("insert at gap %d" % gap)
        return nid
    def m(s): return len(s.order) - 1
    def crossing_ok(s, g, r):
        """gap g usable with length r by Lemma IC's criterion, computed from the definition of crossing."""
        pos = {v: i for i, v in enumerate(s.order)}
        cr = sorted(abs(pos[a] - pos[b]) for a, b in s.edges if min(pos[a], pos[b]) < g <= max(pos[a], pos[b]))
        return cr == list(range(r, s.m() + 1))

def run(st, g, r, word, expect=None):
    """feed word at gap g with length r; expect: list of expected target ids per letter (or None)."""
    if not st.crossing_ok(g, r): raise Fail("gap %d not usable with r=%d" % (g, r))
    targets = []
    for k, ch in enumerate(word):
        m = st.m()
        t = g - r if ch == 'a' else g + r - 1
        if t < 0 or t > m: raise Fail("receiver %d missing (letter %d of %s)" % (t, k, word))
        tid = st.order[t]
        if expect is not None and expect[k] is not None and expect[k] != tid:
            raise Fail("letter %d (%s) feeds %s, expected %s" % (k, ch, tid, expect[k]))
        st.insert(g, tid)
        targets.append(tid)
        if ch == 'b': g += 1
    return g, targets

# ---------- canonical form of unrooted trees
def canon(edges, n):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    # centers by peeling
    deg = {v: len(adj[v]) for v in adj}
    layer = [v for v in adj if deg[v] <= 1]; rem = len(adj)
    while rem > 2:
        rem -= len(layer); nl = []
        for v in layer:
            for w in adj[v]:
                deg[w] -= 1
                if deg[w] == 1: nl.append(w)
            deg[v] = 0
        layer = nl
    def enc(v, p):
        return "(" + "".join(sorted(enc(w, v) for w in adj[v] if w != p)) + ")"
    return min(enc(c, None) for c in layer)

def target_tree(beta, arms):
    edges = []; k = 0
    edges += [("c", "L%d" % i) for i in range(beta)]
    for j, s in enumerate(arms):
        edges.append(("c", "u%d" % j)); edges += [("u%d" % j, "x%d_%d" % (j, i)) for i in range(s)]
    return edges
def same_tree(st, beta, arms):
    n = 1 + beta + len(arms) + sum(arms)
    return len(st.order) == n and canon(st.edges, n) == canon(target_tree(beta, arms), n)

# ---------- seeds
def row_seed(beta, s3):
    """u3's leaves 0..s3-1, c=s3, u1=c+1, leaf c+2, u2=c+3, beta-1 leaves, u3 on top."""
    order = ["w%d" % i for i in range(s3)] + ["c", "u1", "q0", "u2"] + ["q%d" % i for i in range(1, beta)] + ["u3"]
    edges = [("u3", "w%d" % i) for i in range(s3)] + [("c", v) for v in ["u1", "q0", "u2"] + ["q%d" % i for i in range(1, beta)] + ["u3"]]
    return order, edges

def buildable_by_end_insertions(st):
    """reverse: strip end vertices that are end insertions (top leaf attached to 0, bottom leaf attached to top)."""
    order = list(st.order); edges = [tuple(e) for e in st.edges]
    while len(order) > 2:
        pos = {v: i for i, v in enumerate(order)}
        top, bot = order[-1], order[0]
        et = [e for e in edges if top in e]; eb = [e for e in edges if bot in e]
        if len(et) == 1 and bot in et[0]:
            order.pop(); edges.remove(et[0])
        elif len(eb) == 1 and top in eb[0]:
            order.pop(0); edges.remove(eb[0])
        else: return False
    return True

def S2Rp(beta, s1, s2, s3):
    assert s1 % 2 == 0
    order, edges = row_seed(beta, s3); st = St(order, edges)
    if not buildable_by_end_insertions(st): raise Fail("row seed not buildable")
    c = st.lab("c")
    assert c == s3
    g, _ = run(st, c + 2, 2, "b" + "a" * s1, ["u2"] + ["u1"] * s1)
    # run 2 at gap c+3+s1/2, r = 2+s1/2 ; right receiver must be u2
    g2, r2 = c + 3 + s1 // 2, 2 + s1 // 2
    if st.order[g2 + r2 - 1] != "u2": raise Fail("u2 not at right receiver of rung")
    run(st, g2, r2, "b" * (s2 - 1), ["u2"] * (s2 - 1))
    if not same_tree(st, beta, (s1, s2, s3)): raise Fail("wrong tree")
    return st

def S2R(beta, s1, s2, s3):
    assert s2 % 2 == 1
    order, edges = row_seed(beta, s3); st = St(order, edges)
    if not buildable_by_end_insertions(st): raise Fail("row seed not buildable")
    c = st.lab("c")
    run(st, c + 2, 2, "b" * s2, ["u2"] * s2)
    g2, r2 = c + (s2 + 5) // 2, (s2 + 3) // 2
    if st.order[g2 - r2] != "u1": raise Fail("u1 not at left receiver of rung")
    run(st, g2, r2, "a" * s1, ["u1"] * s1)
    if not same_tree(st, beta, (s1, s2, s3)): raise Fail("wrong tree")
    return st

def T3_params(beta, s3, d):
    t3 = beta - 2 * d
    g = min(s3 - t3, d + t3 + 1); j = g + d; c = j + t3 + 1
    return t3, g, j, c

def T3(beta, s1, s2, s3, d):
    t3, g, j, c = T3_params(beta, s3, d)
    if not (t3 >= 0 and d >= 0 and t3 + 1 <= s3 <= d + 2 * t3 + 1): raise Fail("d out of range")
    if s1 - t3 - 1 < 0: raise Fail("s1 < t3+1")
    # seed: u1=0, centre leaves 1..j-1, u3=j, u3 leaves j+1..j+t3, c=j+t3+1, s1-t3-1 leaves of u1 above c
    order = ["u1"] + ["q%d" % i for i in range(1, j)] + ["u3"] + ["w%d" % i for i in range(t3)] + ["c"] + ["y%d" % i for i in range(s1 - t3 - 1)]
    edges = [("c", "u1"), ("c", "u3")] + [("c", "q%d" % i) for i in range(1, j)] + [("u3", "w%d" % i) for i in range(t3)] + [("u1", "y%d" % i) for i in range(s1 - t3 - 1)]
    st = St(order, edges)
    assert st.lab("c") == c and st.lab("u3") == j
    if not buildable_by_end_insertions(st): raise Fail("T3 seed not buildable")
    r = c - g + 1; z = c + 1 - 2 * g
    word = "b" * z + "a" * (t3 + 1) + "b" * (s3 - t3) + "a" * s2
    # expected targets: c (z times), u1 (t3+1), u3 (s3-t3), then a child of c (any, new)  -> check roles after
    exp = ["c"] * z + ["u1"] * (t3 + 1) + ["u3"] * (s3 - t3) + [None] * s2
    g_end, tg = run(st, g, r, word, exp)
    # the last s2 letters must all feed the same vertex, a new leaf of c
    u2 = tg[-1] if s2 else None
    if s2 and any(t != u2 for t in tg[-s2:]): raise Fail("u2 changes")
    if s2:
        if ("c", u2) not in st.edges and (u2, "c") not in st.edges: raise Fail("u2 not adjacent to c")
        first_b_new = [e[0] for e in st.edges if e[1] == "c" and e[0].startswith("n")]
    if not same_tree(st, beta, (s1, s2, s3)): raise Fail("wrong tree")
    return st

def starD(beta, sa, sb, sc):
    """Theorem D with arms (sa first-fed right, sb left), then third arm sc grafted at c."""
    K = beta + 2
    order = ["c"] + ["q%d" % i for i in range(K)]
    edges = [("c", "q%d" % i) for i in range(K)]
    st = St(order, edges)
    M = sa; r = M + 1
    if beta + 2 < 2 * M + 1: raise Fail("D condition")
    g = r
    g, t1 = run(st, g, r, "b" * sa)
    g, t2 = run(st, g, r, "a" * sb)
    if "c" in t1 + t2: raise Fail("c fed")
    # graft third arm at c (label 0): top insertion u3 attached to 0, leaves by bottom insertions attached to top
    m = st.m()
    assert st.lab("c") == 0
    st.insert(m + 1, "c", "U3")
    for i in range(sc): st.insert(0, "U3")
    if not same_tree(st, beta, (sa, sb, sc)): raise Fail("wrong tree D")
    return st

def main(bmax, amax):
    stat = dict(sets=0, uncovered=[], S2Rp=0, S2R=0, T3=0, D=0, fails=[], onerun_claim=0)
    for beta in range(1, bmax + 1):
        for arms in itertools.combinations_with_replacement(range(1, amax + 1), 3):
            stat['sets'] += 1
            perms = set(itertools.permutations(arms))
            covered = False
            # two-run rules: every admissible role assignment
            for (s1, s2, s3) in perms:
                if s1 % 2 == 0:
                    try: S2Rp(beta, s1, s2, s3); stat['S2Rp'] += 1; covered = True
                    except Fail as e: stat['fails'].append(('S2R\'', beta, (s1, s2, s3), str(e)))
                if s2 % 2 == 1:
                    try: S2R(beta, s1, s2, s3); stat['S2R'] += 1; covered = True
                    except Fail as e: stat['fails'].append(('S2R', beta, (s1, s2, s3), str(e)))
            if not covered: stat['uncovered'].append((beta, arms))
            # one-run claim: smallest arm <= 2 beta+1
            a, b, c3 = sorted(arms)
            if a <= 2 * beta + 1:
                stat['onerun_claim'] += 1
                ok = False; errs = []
                if a == 1 and beta % 2 == 1:
                    for (sb, sc) in {(b, c3), (c3, b)}:
                        try: starD(beta, 1, sb, sc); ok = True; stat['D'] += 1
                        except Fail as e: errs.append(('D', str(e)))
                else:
                    t3 = None
                    ds = [d for d in range(0, beta // 2 + 1) if beta - 2 * d + 1 <= a <= d + 2 * (beta - 2 * d) + 1]
                    if not ds: errs.append(('no d', ''))
                    for d in ds:
                        for (s1, s2) in {(b, c3), (c3, b)}:
                            try: T3(beta, s1, s2, a, d); ok = True; stat['T3'] += 1
                            except Fail as e: errs.append(('T3 d=%d' % d, (s1, s2), str(e)))
                if not ok: stat['fails'].append(('ONE-RUN', beta, arms, errs))
                elif errs: stat['fails'].append(('partial', beta, arms, errs))
    return stat

if __name__ == "__main__":
    bmax = int(sys.argv[1]); amax = int(sys.argv[2])
    s = main(bmax, amax)
    print("beta 1..%d, arms 1..%d (unordered triples), parameter sets: %d" % (bmax, amax, s['sets']))
    print("successful executions: S2R' %d, S2R %d, T3 %d, D %d" % (s['S2Rp'], s['S2R'], s['T3'], s['D']))
    print("sets with one-run claim (smallest arm <= 2beta+1): %d" % s['onerun_claim'])
    print("uncovered by two-run rules:", s['uncovered'])
    print("failures:", len(s['fails']))
    for f in s['fails'][:15]: print(f)
