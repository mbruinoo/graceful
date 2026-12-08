# Greedy multi-run conveyor build with lazy slots (a deterministic rule: no backtracking).
#
# State: a real placement (edges on labels 0..m) whose points are NODES.  A node is either a resolved tree
# vertex or a SLOT "some child of P, identity not yet decided".  Every vertex V has rem[V] = children
# still to be created; pend[P] = inner children of P not yet given to a slot that was fed.
# A node is FEEDABLE if it is a resolved V with rem[V] > 0, or a slot of P with pend[P] nonempty (it is
# then resolved to the first vertex of pend[P] in priority order).  Feeding V gives it ALL rem[V]
# children at once (one block of the conveyor), each a new slot of V.
# A RUN at a usable gap g (Lemma IC, length r) starting on side s: feed the head of s, then the head of
# the other list (queue model, check_queue.py), alternating, until a head is not feedable.
# Rule: start from the star of X (max degree; all neighbours are slots of X), then repeatedly
#   1. while the node at label 0 or m is feedable, give it one child by an end insertion (free);
#   2. among all usable interior gaps and both sides, perform the run adding most vertices.
# Unresolved slots at the end are leaves; success iff every vertex was fed completely.
# Every move is applied to the real placement with Lemma IC checked from scratch (conv.insert).
import collections
from conv import insert, Illegal
from walk import rooted, height, subsize, PRIOS

class State:
    def __init__(self, adj, X, prio='deep'):
        self.adj = adj
        par, ch, order = rooted(adj, X)
        info = {'ch': ch, 'h': height(ch, order), 's': subsize(ch, order)}
        key = PRIOS[prio]
        self.inner = {v: len(adj[v]) > 1 for v in adj}
        self.pend = {v: sorted((w for w in ch[v] if self.inner[w]), key=lambda w: key(info, w)) for v in adj}
        self.rem = {v: len(ch[v]) for v in adj}
        self.nodes = [('v', X)]                      # node id -> ('v', vertex) | ('s', parent)
        self.rem[X] = 0
        for _ in adj[X]: self.nodes.append(('s', X))
        self.P = [(0, i) for i in range(1, len(adj[X]) + 1)]
        self.lab = list(range(len(adj[X]) + 1))     # label -> node id
        self.created = len(adj[X]) + 1
    def feedable(self, nid, rem, pend):
        k, x = self.nodes[nid] if not isinstance(nid, tuple) else nid
        if k == 'v': return rem[x] > 0
        return bool(pend[x])

def usable_gaps(P, m):
    lo_by_len = {}
    for a, b in P: lo_by_len[b - a] = a
    out = []
    for g in range(1, m + 1):
        # crossing set must be lengths r..m: walk lengths from m down while crossing
        r = m + 1
        while r - 1 >= 1 and lo_by_len[r - 1] < g <= lo_by_len[r - 1] + r - 1: r -= 1
        # check no shorter bracket crosses
        if all(not (lo_by_len[d] < g <= lo_by_len[d] + d) for d in range(1, r)):
            out.append((g, r))
    return out

def simulate(st, g, r, side):
    """queue-model run; returns list of (side, fed-node-key, count) and gain, without touching st."""
    rem = dict(st.rem); pend = {k: list(v) for k, v in st.pend.items() if v}
    pend = collections.defaultdict(list, pend)
    L = [('n', st.lab[x]) for x in range(g - r, g)]
    R = [('n', st.lab[x]) for x in range(g + r - 1, g - 1, -1)]
    lists = {'a': L, 'b': R}; ptr = {'a': 0, 'b': 0}
    resolved = {}                                   # node key -> vertex
    plan = []; gain = 0; newid = 0
    while True:
        Lx = lists[side]; key = Lx[ptr[side]]
        if key in resolved: V = resolved[key]
        else:
            k, x = st.nodes[key[1]] if key[0] == 'n' else key[1]
            if k == 'v': V = x
            else:
                if not pend[x]: break
                V = pend[x].pop(0); resolved[key] = V
        c = rem[V]
        if c == 0: break
        other = 'b' if side == 'a' else 'a'
        for _ in range(c):
            lists[other].append(('new', ('s', V), newid)); newid += 1
        rem[V] = 0; gain += c; plan.append((side, key, V, c))
        ptr[other] += c; side = other
    return plan, gain

def run_rule(adj, X=None, prio='deep', maxruns=200, log=None):
    if X is None: X = max(adj, key=lambda v: (len(adj[v]), -v))
    st = State(adj, X, prio)
    runs = 0; ends = 0
    while True:
        m = len(st.P)
        # 1. end insertions
        progress = True
        while progress:
            progress = False
            for gend, tl in ((0, None), (None, 0)):
                m = len(st.P)
                t = m if gend == 0 else 0
                g = 0 if gend == 0 else m + 1
                nid = st.lab[t]; k, x = st.nodes[nid]
                if k == 's':
                    if not st.pend[x]: continue
                    V = st.pend[x].pop(0); st.nodes[nid] = ('v', V)
                else: V = x
                if st.rem[V] <= 0: continue
                nn = len(st.nodes); st.nodes.append(('s', V))
                st.P, st.lab, _ = insert(st.P, st.lab, g, t, nn); st.rem[V] -= 1; ends += 1; progress = True
        if all(v == 0 for v in st.rem.values()) and not any(st.pend.values()): break
        best = None
        for g, r in usable_gaps(st.P, len(st.P)):
            if g - r < 0 or g + r - 1 > len(st.P): continue     # both receivers must exist
            for side in 'ab':
                plan, gain = simulate(st, g, r, side)
                if gain and (best is None or gain > best[0]): best = (gain, g, r, side, plan)
        if best is None: return None, runs, 'stuck'
        gain, g, r, side, plan = best
        runs += 1
        if log is not None: log.append((g, r, side, gain, [V for _, _, V, _ in plan]))
        apply_plan(st, g, r, plan)
        if runs >= maxruns: return None, runs, 'maxruns'
    # verify: resolve remaining slots to leaves, compare edges
    pools = {v: [w for w in adj[v] if not st.inner[w]] for v in adj}
    par, ch, _ = rooted(adj, X)
    pools = {v: [w for w in ch[v] if not st.inner[w]] for v in adj}
    ident = {}
    for nid, (k, x) in enumerate(st.nodes):
        ident[nid] = x if k == 'v' else pools[x].pop()
    got = set(frozenset((ident[st.lab[a]], ident[st.lab[b]])) for a, b in st.P)
    want = set(frozenset((v, w)) for v in adj for w in adj[v])
    ok = got == want and sorted(b - a for a, b in st.P) == list(range(1, len(st.P) + 1))
    return ok, runs, ends

def apply_plan(st, g, r, plan):
    """replay the queue-model plan on the real placement; new nodes created in order of feeding."""
    keymap = {}            # plan key -> node id
    newcount = 0
    created_order = []     # node ids of new slots in creation order (matches 'new' ids in simulate)
    for side, key, V, c in plan:
        if key[0] == 'n': nid = key[1]
        else: nid = created_order[key[2]]
        st.nodes[nid] = ('v', V)
        for _ in range(c):
            t = g - r if side == 'a' else g + r - 1
            if st.lab[t] != nid: raise Illegal(f'receiver label {t} holds node {st.lab[t]}, plan says {nid}')
            nn = len(st.nodes); st.nodes.append(('s', V)); created_order.append(nn)
            st.P, st.lab, r2 = insert(st.P, st.lab, g, t, nn)
            if r2 != r: raise Illegal('r changed')
            if side == 'b': g += 1
        st.rem[V] = 0
        # V resolved from a slot of its parent: remove from pend
        for p, lst in st.pend.items():
            if V in lst: lst.remove(V); break
