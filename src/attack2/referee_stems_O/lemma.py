"""Referee O: hypotheses (T,B,S,K,P,O) of README Lemma 22.1, the lemma's
construction, and a direct check against the tree definition."""


def side(k):
    return 'top' if k % 2 == 1 else 'bot'


def hypotheses(stems, J, A, q):
    """Return a list of failed hypothesis names ([] if all hold)."""
    bad = []
    if len(stems) != J or any(len(st['path']) != A or len(st['leaves']) != q
                              for st in stems):
        return ['shape']
    hub_side = side(A)
    other = 'bot' if hub_side == 'top' else 'top'
    top, bot, same_len, co, deltas, slots = [], [], [], [], [], []
    for st in stems:
        c = [0] + list(st['path'])
        for k in range(1, A + 1):
            (top if side(k) == 'top' else bot).append(c[k])
            co.append(c[k - 1] + c[k])
        for (x, sd) in st['leaves']:
            s_ = hub_side if sd == 'same' else other
            (top if s_ == 'top' else bot).append(x)
            if sd == 'same':
                same_len.append(abs(c[A] - x))
            else:
                co.append(c[A] + x)
        deltas.append(st['delta'])
        slots.append(c[A] + st['delta'])
    T = len(top)
    B = J * (A + q) - T
    s = len(same_len)
    K = J * (A + q) - s
    if sorted(top) != list(range(0, T)):
        bad.append('T')
    if sorted(bot) != list(range(1, B + 1)):
        bad.append('B')
    if sorted(same_len) != list(range(1, s + 1)):
        bad.append('S')
    if sorted(co) != list(range(0, K)):
        bad.append('K')
    want = range(T, T + J) if hub_side == 'top' else range(B + 1, B + J + 1)
    if sorted(deltas) != list(range(s + 1, s + J + 1)) or sorted(slots) != list(want):
        bad.append('P')
    for st in stems:
        c = [0] + list(st['path'])
        if any(c[k] <= c[k - 2] for k in range(3, A + 1)):
            bad.append('O'); break
        if any(sd == 'opp' and x <= c[A - 1] for (x, sd) in st['leaves']):
            bad.append('O'); break
    return bad


def build(stems, J, A, q, M):
    """Lemma 22.1: returns (m, edges) with edges as (parent_label, child_label)."""
    R = M - q
    m = J * (A + M)
    hub_side = side(A)
    other = 'bot' if hub_side == 'top' else 'top'

    def lab(x, sd):
        return m - x if sd == 'top' else x

    edges = []
    for st in stems:
        c = [0] + list(st['path'])
        L = [0] + [lab(c[k], side(k)) for k in range(1, A + 1)]
        for k in range(1, A + 1):
            edges.append((L[k - 1], L[k]))
        for (x, sd) in st['leaves']:
            edges.append((L[A], lab(x, hub_side if sd == 'same' else other)))
        for t in range(R):
            edges.append((L[A], lab(c[A] + st['delta'] + J * t, hub_side)))
    return m, edges


def tree_ok(m, edges, J, A, M):
    """Direct check: labels 0..m once, lengths 1..m once, shape S(J,A,M)
    rooted at the centre labelled 0, lengths strictly decreasing away from 0.
    Uses only the edge list (parent/child orientation is recomputed)."""
    verts = set()
    for a, b in edges:
        verts.add(a); verts.add(b)
    if len(edges) != m or verts != set(range(m + 1)):
        return 'labels'
    if sorted(abs(a - b) for a, b in edges) != list(range(1, m + 1)):
        return 'lengths'
    adj = {v: [] for v in verts}
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    # shape: rooted at 0 (connected with m edges on m+1 vertices => tree)
    par = {0: None}
    order = [0]
    for v in order:
        for w in adj[v]:
            if w not in par:
                par[w] = v; order.append(w)
            elif w != par[v]:
                return 'cycle'
    if len(order) != m + 1:
        return 'disconnected'
    ch = {v: [w for w in adj[v] if w != par[v]] for v in verts}
    if len(ch[0]) != J:
        return 'shape'
    for w in ch[0]:
        v = w
        for _ in range(A - 1):
            if len(ch[v]) != 1:
                return 'shape'
            v = ch[v][0]
        if len(ch[v]) != M or any(ch[x] for x in ch[v]):
            return 'shape'
    # decreasing away from 0
    for v in verts:
        if par[v] is None:
            continue
        L = abs(v - par[v])
        if any(abs(v - w) >= L for w in ch[v]):
            return 'decrease'
    return None
