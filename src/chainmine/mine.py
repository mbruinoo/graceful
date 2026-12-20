"""Statistics over build chains (format of src/peelreplay/replay.py).  usage: mine.py chainfile [maxn] [minn]"""
import sys, collections
C = collections.Counter
def parse(f):
    tag = None
    for ln in open(f):
        t = ln.split()
        if not t: continue
        if t[0] == "TREE":
            tag, n, root = t[1], int(t[2]), int(t[3]); nums = list(map(int, t[4:])); E = list(zip(nums[0::2], nums[1::2])); steps = []
        elif t[0] == "START": start = (int(t[1]), int(t[2]))
        elif t[0] in "LD": steps.append((t[0], [(int(x.split(":")[0]), int(x.split(":")[1])) for x in t[1:]]))
        elif t[0] == "END": yield tag, n, root, E, start, steps
def analyse(tag, n, root, E, start, steps, S):
    adj = collections.defaultdict(list)
    for a, b in E: adj[a].append(b); adj[b].append(a)
    # depth / subtree size rooted at start[0]
    r = start[0]; par = {r: None}; dep = {r: 0}; order = [r]
    for v in order:
        for w in adj[v]:
            if w not in par: par[w] = v; dep[w] = dep[v] + 1; order.append(w)
    sub = {v: 1 for v in par}
    for v in reversed(order):
        if par[v] is not None: sub[par[v]] += sub[v]
    line = [start[0], start[1]]   # vertices by slot
    placed = {start[0], start[1]}
    for kind, new in steps:
        new = sorted(new); m = len(line); M = m + len(new)
        taken = {x for x, _ in new}; free = [x for x in range(M) if x not in taken]
        newline = [None] * M
        for i, v in enumerate(line): newline[free[i]] = v
        for x, w in new: newline[x] = w
        pos = {v: i for i, v in enumerate(newline)}
        # lengths before
        olen = {}
        for v in line:
            for w in adj[v]:
                if w in placed and w > v or (w in placed and v > w and False): pass
        recs = []
        for x, w in new:
            p = [u for u in adj[w] if u in placed][0] if any(u in placed for u in adj[w]) else None
            # gap index: number of old dots left of x
            g = sum(1 for y in free if y < x)
            d = abs(pos[w] - pos[p]); pold = line.index(p)
            # crossing count of gap g among old brackets
            k = 0
            for a in line:
                for b in adj[a]:
                    if b in placed and line.index(a) < g <= line.index(b): k += 1
            recs.append(dict(g=g, m=m, M=M, d=d, p=p, pold=pold, k=k, left=pos[p] < pos[w], w=w))
        S["steps"][kind] += 1; S["size_kind"][(M, kind)] += 1
        for rc in recs:
            m_, g = rc["m"], rc["g"]
            S["gap_end"][("end" if g in (0, m_) else "inner")] += 1
            S["gap_mindist"][min(g, m_ - g)] += 1
            S["gap_rel"][round(g / m_, 1)] += 1
            S["d_from_longest"][(rc["M"] - 1) - rc["d"]] += 1
            S["d_is_longest"][rc["d"] == rc["M"] - 1] += 1
            S["d_is_1"][rc["d"] == 1] += 1
            S["parent_side"][rc["left"]] += 1
            S["k_over_m"][round(rc["k"] / m_, 1)] += 1
            S["pdist_to_gap"][min(abs(rc["pold"] - g), 5)] += 1
            S["parent_slot_rel"][round(rc["pold"] / (m_ - 1), 1)] += 1
            S["parent_is_end"][rc["pold"] in (0, m_ - 1)] += 1
        if kind == "D":
            a, b = recs
            S["D_sameparent"][a["p"] == b["p"]] += 1
            S["D_gapdiff"][min(abs(a["g"] - b["g"]), 6)] += 1
            S["D_both_ends"][(a["g"] in (0, a["m"]), b["g"] in (0, b["m"]))] += 1
            S["D_parent_adj"][abs(a["pold"] - b["pold"]) == 1] += 1
        # order of addition among frontier candidates
        front = [(w, u) for u in placed for w in adj[u] if w not in placed]
        ws = [rc["w"] for rc in recs]
        for w in ws:
            S["ord_depth_min"][dep[w] == min(dep[x] for x, _ in front)] += 1
            S["ord_depth_max"][dep[w] == max(dep[x] for x, _ in front)] += 1
            S["ord_sub_max"][sub[w] == max(sub[x] for x, _ in front)] += 1
            S["ord_sub_min"][sub[w] == min(sub[x] for x, _ in front)] += 1
            S["ord_leaf"][len(adj[w]) == 1] += 1
            S["ord_parentdeg_max"][len(adj[[u for u in adj[w] if u in placed][0]]) == max(len(adj[u]) for _, u in front)] += 1
            S["ord_frontsize"][min(len(front), 6)] += 1
        placed |= set(ws); line = newline
    S["trees"] += 1; S["nD"][sum(1 for k, _ in steps if k == "D")] += 1
    S["Dfrac_by_n"][(n // 5 * 5, "D")] += sum(1 for k, _ in steps if k == "D"); S["Dfrac_by_n"][(n // 5 * 5, "all")] += len(steps)
if __name__ == "__main__":
    f = sys.argv[1]; lo = int(sys.argv[3]) if len(sys.argv) > 3 else 0; hi = int(sys.argv[2]) if len(sys.argv) > 2 else 999
    S = collections.defaultdict(C); S["trees"] = 0
    for rec in parse(f):
        if lo <= rec[1] <= hi: analyse(*rec, S)
    for k in S:
        if isinstance(S[k], int): print(k, S[k]); continue
        tot = sum(S[k].values())
        print(k, " ".join("%s:%d(%.0f%%)" % (a, b, 100 * b / tot) for a, b in sorted(S[k].items(), key=lambda x: str(x[0]))))
