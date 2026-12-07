"""Referee BN: literal execution of the Theorem D construction (leafy2/REPORT.md section 3),
written independently of the helper's code.  Placement = list lab2v (label -> vertex id) + edges (vertex ids)."""
import sys, itertools

def crossing(lab2v, edges, g):
    pos = {v: i for i, v in enumerate(lab2v)}
    out = []
    for u, v in edges:
        x, y = sorted((pos[u], pos[v]))
        if x < g <= y:
            out.append(y - x)
    return sorted(out)

def usable(lab2v, edges, g):
    m = len(lab2v) - 1
    c = crossing(lab2v, edges, g)
    r = m + 1 - len(c)
    return r if c == list(range(r, m + 1)) else None

def graceful(lab2v, edges):
    pos = {v: i for i, v in enumerate(lab2v)}
    d = sorted(abs(pos[u] - pos[v]) for u, v in edges)
    return d == list(range(1, len(lab2v)))

def insert(lab2v, edges, g, u):
    nv = len(lab2v)
    return lab2v[:g] + [nv] + lab2v[g:], edges + [(u, nv)]

def rooted_canon(edges, root, nverts):
    adj = [[] for _ in range(nverts)]
    for u, v in edges:
        adj[u].append(v); adj[v].append(u)
    def f(x, p):
        return "(" + "".join(sorted(f(y, x) for y in adj[x] if y != p)) + ")"
    return f(root, -1)

def target_canon(b, arms):
    # centre 0, b leaves, arms
    edges = []; nv = 1
    for _ in range(b):
        edges.append((0, nv)); nv += 1
    for s in arms:
        w = nv; edges.append((0, w)); nv += 1
        for _ in range(s):
            edges.append((w, nv)); nv += 1
    return rooted_canon(edges, 0, nv)

def Mof(order):
    R = order[0::2]; L = order[1::2]
    cand = [sum(L[:j - 1]) for j in range(1, len(R) + 1)] + [sum(R[:j]) for j in range(1, len(L) + 1)]
    return max(cand) if cand else 0

def run_conveyor(b, order, r, check_pred=True):
    """star with K=b+k leaves at centre 0, conveyor at gap r, word b^{s1} a^{s2} ...
    Returns (ok, message, lab2v, edges)."""
    k = len(order); K = b + k
    lab2v = [0]; edges = []
    for i in range(1, K + 1):           # top insertions: gap m+1, joined to label 0
        m = len(lab2v) - 1
        if usable(lab2v, edges, m + 1) is None: return False, "top not usable", None, None
        lab2v, edges = insert(lab2v, edges, m + 1, lab2v[0])
    if not graceful(lab2v, edges): return False, "star not graceful", None, None
    g = r
    word = []
    for i, s in enumerate(order):
        word += ['b' if i % 2 == 0 else 'a'] * s
    fed = {}
    for ch in word:
        m = len(lab2v) - 1
        if not (1 <= g <= m): return False, "gap left interior", None, None
        rr = usable(lab2v, edges, g)
        if rr != r: return False, f"gap {g} usable length {rr} != {r}", None, None
        lab = g - r if ch == 'a' else g + r - 1
        if not (0 <= lab <= m): return False, f"receiver label {lab} missing", None, None
        u = lab2v[lab]
        fed[u] = fed.get(u, 0) + 1
        lab2v, edges = insert(lab2v, edges, g, u)
        if not graceful(lab2v, edges): return False, "not graceful", None, None
        if ch == 'b': g += 1
    if lab2v[0] != 0: return False, "centre left label 0", None, None
    if rooted_canon(edges, 0, len(lab2v)) != target_canon(b, order):
        return False, "wrong final tree", lab2v, edges
    if check_pred:
        # predicted fed vertices: original star leaf ids == original labels
        R = order[0::2]; L = order[1::2]
        pred = {}
        for j in range(1, len(R) + 1):
            pred[2 * r - 1 - sum(L[:j - 1])] = R[j - 1]
        for j in range(1, len(L) + 1):
            pred[sum(R[:j])] = L[j - 1]
        if pred != fed: return False, f"fed {fed} != predicted {pred}", lab2v, edges
    return True, "", lab2v, edges

def multiset_perms(arms):
    return sorted(set(itertools.permutations(arms)))

def partitions_all(total, maxpart=None):
    # multisets of positive ints summing... we need all arm multisets: generate nonincreasing tuples
    pass

def arm_multisets(budget):
    """all nonincreasing tuples (s_1>=...>=s_k>=1), k>=0, with sum(s_i+1) <= budget"""
    res = []
    def rec(prefix, maxs, left):
        res.append(tuple(prefix))
        for s in range(min(maxs, left - 1), 0, -1):
            rec(prefix + [s], s, left - s - 1)
    rec([], 10**9, budget)
    return res

if __name__ == "__main__":
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    stats = dict(params=0, orders=0, hyp=0, hyp_ok=0, hyp_fail=0, nohyp=0, nohyp_any_r_ok=0, insertions=0)
    fails = []
    for n in range(2, NMAX + 1):
        for b in range(0, n):
            for arms in arm_multisets(n - 1 - b):
                if 1 + b + sum(s + 1 for s in arms) != n: continue
                if b + len(arms) == 0: continue
                stats['params'] += 1
                for order in multiset_perms(arms):
                    stats['orders'] += 1
                    k = len(order); K = b + k; M = Mof(order)
                    if K >= 2 * M + 1:
                        stats['hyp'] += 1
                        ok, msg, _, _ = run_conveyor(b, order, M + 1)
                        stats['insertions'] += sum(order)
                        if ok: stats['hyp_ok'] += 1
                        else: stats['hyp_fail'] += 1; fails.append((b, order, msg))
                    else:
                        stats['nohyp'] += 1
                        for r in range(1, K + 1):
                            ok, msg, _, _ = run_conveyor(b, order, r, check_pred=False)
                            if ok:
                                stats['nohyp_any_r_ok'] += 1; fails.append(("SHARPNESS", b, order, r)); break
        print(n, dict(stats), flush=True)
    print("failures/sharpness exceptions:", fails[:20], len(fails))
