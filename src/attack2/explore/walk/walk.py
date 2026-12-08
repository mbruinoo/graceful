# One-run conveyor builder with lazy slots (no search).
#
# Seed: star of the root X with Ds of X's neighbours at labels 1..Ds (X at 0), gap g = r (2r-1 <= Ds).
# Queue model (check_queue.py): L = [X, slot x (r-1)], R = [slot x r]; every slot of the star is "a child
# of X whose identity is decided when it is needed".  Then X is fed its remaining deg(X)-Ds children (if
# any) and the conveyor alternates: the head of the list just appended to is fed all its children.
# When a head is a slot of parent P, it becomes an inner child of P chosen by the priority rule; slots
# that are passed over become leaves of P.  The builder stops at the first impossible step:
#   'leaf'      a head lands on a slot of P but P has no inner child left (would feed a leaf)
#   'skip'      a slot of P is passed over but P has no leaf left (an inner child would never be fed)
#   'stall'     a head is a vertex with no children left while the tree is unfinished
#   'seed'      the star seed does not fit (X has too few leaves for the labels outside the queues)
# Every success is replayed on real placements with Lemma IC checked from scratch (conv.py).
import collections
from conv import star_seed, replay_run, check_tree, Illegal

def rooted(adj, X):
    par = {X: None}; order = [X]
    for v in order:
        for w in adj[v]:
            if w not in par: par[w] = v; order.append(w)
    ch = {v: [w for w in adj[v] if par.get(w) == v] for v in adj}
    return par, ch, order

def height(ch, order):
    h = {}
    for v in reversed(order): h[v] = 1 + max((h[w] for w in ch[v]), default=-1)
    return h

def subsize(ch, order):
    s = {}
    for v in reversed(order): s[v] = 1 + sum(s[w] for w in ch[v])
    return s

PRIOS = {
    'few':   lambda info, v: (len(info['ch'][v]), v),            # fewest children first
    'many':  lambda info, v: (-len(info['ch'][v]), v),
    'deep':  lambda info, v: (-info['h'][v], v),                 # tallest subtree first
    'flat':  lambda info, v: (info['h'][v], v),
    'big':   lambda info, v: (-info['s'][v], v),
    'small': lambda info, v: (info['s'][v], v),
}

def build(adj, X, Ds, r, prio='deep', verify=True, trace=None):
    n = len(adj)
    par, ch, order = rooted(adj, X)
    info = {'ch': ch, 'h': height(ch, order), 's': subsize(ch, order)}
    sided = isinstance(prio, dict)          # {'a': key for slots in the L list, 'b': key for slots in R}
    if sided: keys = {sd: (PRIOS[k] if isinstance(k, str) else k) for sd, k in prio.items()}
    key = None if sided else (PRIOS[prio] if isinstance(prio, str) else prio)
    isinner = {v: len(adj[v]) > 1 for v in adj}
    pend = {v: sorted((w for w in ch[v] if isinner[w]), key=(lambda w: keys['a'](info, w)) if sided else (lambda w: key(info, w))) for v in adj}
    leafs = {v: [w for w in ch[v] if not isinner[w]] for v in adj}
    leafleft = {v: len(leafs[v]) for v in adj}
    if not (2 * r - 1 <= Ds <= len(adj[X])) or r < 1: return 'seed', None
    commit = Ds - (2 * r - 1)
    leafleft[X] -= commit
    if leafleft[X] < 0: return 'seed', None
    # slots: [parent, resolved vertex or None, fed flag]
    def slot(p): return [p, None, False, None]
    starL = [slot(X) for _ in range(r - 1)]; starR = [slot(X) for _ in range(r)]
    Xs = [None, X, False, None]
    Lst = [Xs] + starL; Rst = list(starR)
    lists = {'a': Lst, 'b': Rst}          # 'a' side = L list (left receiver), 'b' = R list
    ptr = {'a': 0, 'b': 0}
    moves = []                            # (side, slot)
    ninner = sum(1 for v in adj if isinner[v]); nfed = 0
    remaining = {v: len(ch[v]) for v in adj}; remaining[X] = len(adj[X]) - Ds
    if remaining[X] == 0: Xs[2] = True; nfed += 1   # X complete in the seed
    side = 'a' if remaining[X] > 0 else 'b'
    def resolve_leaf(s):
        p = s[0]
        if leafleft[p] <= 0: return False
        leafleft[p] -= 1; s[1] = ('leaf', p); return True
    steps = 0
    while True:
        steps += 1
        if steps > 4 * n: return 'loop', None
        L = lists[side]; s = L[ptr[side]]
        if s[1] is None:
            p = s[0]
            if not pend[p]: return f'leaf@{nfed}', None
            if sided:
                j = min(range(len(pend[p])), key=lambda i: keys[side](info, pend[p][i]))
                s[1] = pend[p].pop(j)
            else: s[1] = pend[p].pop(0)
        V = s[1]
        if isinstance(V, tuple): return f'leaf@{nfed}', None
        c = remaining[V]
        if c == 0: return f'stall@{nfed}', None
        other = 'b' if side == 'a' else 'a'
        O = lists[other]
        for _ in range(c):
            ns = slot(V); O.append(ns); moves.append((side, ns))
        remaining[V] = 0; s[2] = True; nfed += 1
        if trace is not None: trace.append((side, V, c))
        # pop c heads of the other list
        for j in range(ptr[other], ptr[other] + c):
            t = O[j]
            if t[2]: continue
            if t[1] is None:
                if not resolve_leaf(t): return f'skip@{nfed}', None
            elif not isinstance(t[1], tuple):
                if remaining[t[1]] > 0: return f'skip@{nfed}', None
        ptr[other] += c
        if nfed == ninner: break
        side = other
    # finish: unresolved slots are leaves
    for Lx in lists.values():
        for t in Lx:
            if t[1] is None and t[0] is not None:
                if not resolve_leaf(t): return 'end', None
    if any(pend[v] for v in adj) or any(leafleft[v] for v in adj): return 'end', None
    if not verify: return 'ok', None
    # replay on real placements
    pools = {v: list(leafs[v]) for v in adj}
    def ident(t):
        if t[3] is None:
            t[3] = pools[t[1][1]].pop() if isinstance(t[1], tuple) else t[1]
        return t[3]
    seedleaves = [None] * (Ds + 1)
    for i in range(1, r): seedleaves[i] = ident(starL[i - 1])
    for i in range(r): seedleaves[2 * r - 1 - i] = ident(starR[i])
    for i in range(2 * r, Ds + 1): seedleaves[i] = pools[X].pop()
    P, lab = star_seed(X, seedleaves[1:])
    mv = [(sd, ident(t)) for sd, t in moves]
    try:
        P, lab, g = replay_run(P, lab, r, r, mv)
    except Illegal as e:
        return 'REPLAY-ILLEGAL ' + str(e), None
    edges = [(v, w) for v in adj for w in adj[v] if v < w]
    if not check_tree(P, lab, edges): return 'REPLAY-WRONG', None
    return 'ok', (P, lab)
