# spiders.py : item 2. For each three-leg spider with no L+D build, find a chain
#   [L moves from one edge building the path of two legs into an all-crossing (alpha) placement] + [one B move whose
#   block is the third leg, a graceful path with the right end label].
# Writes chains/<tag>.chain and replays each with chainB.replay (definitions only).
import sys, os, random, time
import chainB

SPIDERS = [(5, 20, 26), (6, 14, 33), (6, 15, 32), (5, 16, 33), (6, 15, 33)]

def spider_tree(legs):
    """centre 0; leg j vertices numbered consecutively outward. returns edge list and list of leg vertex lists"""
    E = []; nxt = 1; L = []
    for ln in legs:
        prev = 0; vs = []
        for _ in range(ln): E.append((prev, nxt)); vs.append(nxt); prev = nxt; nxt += 1
        L.append(vs)
    return E, L

def zigzag(N):
    """alpha labelling of the path v_0..v_{N-1}: 0, N-1, 1, N-2, ... ; small side 0..ceil(N/2)-1"""
    return [i // 2 if i % 2 == 0 else N - 1 - i // 2 for i in range(N)]

def path_end(c, q, tlimit=20.0):
    """graceful labelling of the path on c vertices starting at label q (list of labels), by DFS; None if not found"""
    m = c - 1
    if c == 1: return [0] if q == 0 else None
    used = [False] * (m + 1); dused = [False] * (m + 1); seq = [q]; used[q] = True
    t0 = time.time(); random.seed(q * 1000 + c)
    def ok_future(e):
        # largest unused difference must still be realisable by a pair (end or unused, unused)
        D = m
        while D >= 1 and dused[D]: D -= 1
        if D < 1: return True
        for u in range(0, m + 1 - D):
            a, b = u, u + D
            if (not used[a] or a == e) and (not used[b] or b == e) and not (used[a] and used[b]): return True
        return False
    def dfs(e):
        if len(seq) == c: return True
        if time.time() - t0 > tlimit: return False
        cand = [z for z in range(m + 1) if not used[z] and not dused[abs(z - e)]]
        cand.sort(key=lambda z: -abs(z - e))
        for z in cand:
            d = abs(z - e); used[z] = dused[d] = True; seq.append(z)
            if ok_future(z) and dfs(z): return True
            seq.pop(); used[z] = dused[d] = False
        return False
    return list(seq) if dfs(q) else None

def peel_chain(order_labels, Efull, two=True):
    """order_labels: dict vertex -> label (a graceful path placement). Find an L/D reverse peeling to one edge by DFS
    and return forward chain lines (seed + L/D lines)."""
    E = [e for e in Efull if e[0] in order_labels and e[1] in order_labels]
    memo = set()
    def rec(lab):
        if len(lab) == 2: return []
        key = tuple(sorted(lab.items()))
        if key in memo: return None
        deg = {v: 0 for v in lab}
        for u, v in E:
            if u in lab and v in lab: deg[u] += 1; deg[v] += 1
        for w in [v for v in lab if deg[v] == 1]:
            z = lab[w]; new = {v: (y - (y > z)) for v, y in lab.items() if v != w}
            if chainB.graceful(new, E):
                par = [u if v == w else v for u, v in E if w in (u, v) and (u in new or v in new)][0]
                r = rec(new)
                if r is not None: return [(new, ('L', z, new[par], w))] + r
        lv = [v for v in lab if deg[v] == 1]
        if two:
            for i in range(len(lv)):
                for j in range(i + 1, len(lv)):
                    wa, wb = lv[i], lv[j]
                    if lab[wa] > lab[wb]: wa, wb = wb, wa
                    za, zb = lab[wa], lab[wb]
                    new = {v: y - (y > za) - (y > zb) for v, y in lab.items() if v not in (wa, wb)}
                    if len(new) < 2 or not chainB.graceful(new, E): continue
                    pa = [u if v == wa else v for u, v in E if wa in (u, v) and (u in new or v in new)][0]
                    pb = [u if v == wb else v for u, v in E if wb in (u, v) and (u in new or v in new)][0]
                    if pa not in new or pb not in new: continue
                    r = rec(new)
                    if r is not None: return [(new, ('D', za, zb - 1, new[pa], wa, new[pb], wb))] + r
        memo.add(key); return None
    steps = rec(dict(order_labels))
    if steps is None: return None
    first = steps[-1][0] if steps else order_labels
    inv = {z: v for v, z in first.items()}
    lines = ["seed %d %d" % (inv[0], inv[1])]
    for new, mv in reversed(steps): lines.append(" ".join(map(str, mv)))
    return lines

import json
PATHS = json.load(open("paths_LD.json")) if os.path.exists("paths_LD.json") else {}
NEED_BUILDABLE_BLOCK = True
def solve(legs):
    a, b, c = legs; E, L = spider_tree(legs)
    head = "tree " + " ".join("%d %d" % e for e in E)
    for blk_leg in [2, 1, 0]:
        others = [j for j in range(3) if j != blk_leg]
        for flip_order in [False, True]:
            A, Bl = (others[::-1] if flip_order else others)
            pathv = list(reversed(L[A])) + [0] + L[Bl]           # A_p .. A_1, x, B_1 .. B_q
            N = len(pathv); cb = len(L[blk_leg])
            cands = [list(p) for p in PATHS.get(str(N), [])]
            cands = cands + [list(reversed(p)) for p in cands] + [zigzag(N), [N - 1 - z for z in zigzag(N)]]
            for comp, f in enumerate(cands):
                lab = dict(zip(pathv, f)); m = N - 1
                # all-crossing gaps of this placement
                gaps = [g for g in range(m + 2) if all(min(lab[u], lab[v]) <= g - 1 < max(lab[u], lab[v]) for u, v in E if u in lab and v in lab)]
                X = lab[0]
                for g in gaps:
                    if X <= g - 1 and g <= X + cb <= g + cb - 1: q = X + cb - g
                    elif X >= g and X <= g + cb - 1: q = X - g
                    else: continue
                    pl = None; src = "L+D-buildable path"
                    for p in PATHS.get(str(cb), []):
                        if p[0] == q: pl = list(p); break
                        if p[-1] == q: pl = list(reversed(p)); break
                    if pl is None:
                        if NEED_BUILDABLE_BLOCK: continue
                        pl = path_end(cb, q); src = "DFS path (not L+D-buildable)"
                    if pl is None: continue
                    ch = peel_chain(lab, E)
                    if ch is None: continue
                    blkv = L[blk_leg]                               # C_1 .. C_c, C_1 adjacent to the centre
                    bline = "B %d %d %d " % (g, X, q) + " ".join("%d %d" % (v, z) for v, z in zip(blkv, pl))
                    return [head] + ch + [bline], dict(block_leg=legs[blk_leg], path_legs=(legs[A], legs[Bl]), cand=comp, block_source=src,
                                                     g=g, X=X, q=q, block=pl)
    return None, None

if __name__ == "__main__":
    os.makedirs("chains", exist_ok=True)
    for legs in SPIDERS:
        tag = "S_%d_%d_%d" % legs
        lines, info = solve(legs)
        if lines is None: print(tag, "NOT FOUND"); continue
        open("chains/%s.chain" % tag, "w").write("\n".join(lines) + "\n")
        n, cnt, ac, labs = chainB.replay(lines)
        bl = info['block']; bch = peel_chain({i: z for i, z in enumerate(bl)}, [(i, i + 1) for i in range(len(bl) - 1)])
        if bch: open("chains/%s.block.chain" % tag, "w").write("tree " + " ".join("%d %d" % (i, i + 1) for i in range(len(bl) - 1)) + "\n" + "\n".join(bch) + "\n")
        info['block_chain_moves'] = None if bch is None else [x.split()[0] for x in bch[1:]].count('L'), None if bch is None else [x.split()[0] for x in bch[1:]].count('D')
        print(tag, "n=%d" % n, "moves L=%d D=%d B=%d" % (cnt['L'], cnt['D'], cnt['B']), "B all-crossing=%s" % ac, info, flush=True)
