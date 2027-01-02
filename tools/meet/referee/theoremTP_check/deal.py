"""Exact dealer and edge test. The rest is labelled by the caller in coordinates; leaves are dealt by exact matching
(free number x goes to the pile on h with length |x-h|), so no property of the page's dealing lemmas is assumed."""
def deal(core_num, core_len, M, piles):
    """core_num: numbers of 1..M in use; core_len: lengths of 1..M in use; piles: [(number, count), (number, count)].
    Returns a list [(leaf_number, pile_index)] or None."""
    (h0, c0), (h1, c1) = piles
    nums = [x for x in range(1, M+1) if x not in core_num]
    lens = set(range(1, M+1)) - core_len
    if len(nums) != c0+c1 or len(lens) != len(nums): return None
    opt = {}; rev = {l: [] for l in lens}
    for x in nums:
        o = []
        for i, h in enumerate((h0, h1)):
            l = abs(x-h)
            if l in lens: o.append((l, i)); rev[l].append(x)
        if not o: return None
        opt[x] = o
    match = {}; used = set(); cnt = [0, 0]
    def take(x, l, i): match[x] = (l, i); used.add(l); cnt[i] += 1
    # forced moves (degree one on either side), until every remaining number and length has degree two
    degn = {x: len(opt[x]) for x in nums}; degl = {l: len(rev[l]) for l in lens}
    stack = [('n', x) for x in nums if degn[x] == 1] + [('l', l) for l in lens if degl[l] == 1]
    while stack:
        k, y = stack.pop()
        if k == 'n':
            if y in match: continue
            o = [(l, i) for l, i in opt[y] if l not in used]
            if not o: return None
            x = y; l, i = o[0]
        else:
            if y in used: continue
            o = [(x, i) for x in rev[y] if x not in match for ll, i in opt[x] if ll == y]
            if not o: return None
            x, i = o[0]; l = y
        take(x, l, i)
        for ll, _ in opt[x]:
            if ll not in used:
                degl[ll] -= 1
                if degl[ll] == 0: return None
                if degl[ll] == 1: stack.append(('l', ll))
        for z in rev[l]:
            if z not in match:
                degn[z] -= 1
                if degn[z] == 0: return None
                if degn[z] == 1: stack.append(('n', z))
    rev = {l: [x for x in rev[l] if x not in match] for l in lens if l not in used}
    if any(len(r) != 2 for r in rev.values()) or any(degn[x] != 2 for x in nums if x not in match): raise RuntimeError('dealer: degree')
    # remaining components are cycles: two matchings each
    comps = []; seen = set()
    for x in nums:
        if x in match or x in seen: continue
        if opt[x][0][0] == opt[x][1][0]:          # the half of the second pile's number: one leaf, either pile
            comps.append([[(x, opt[x][0][0], 0)], [(x, opt[x][0][0], 1)]]); seen.add(x); continue
        ms = []
        for start in (0, 1):
            cur = x; l, i = opt[x][start]; m = []
            while True:
                m.append((cur, l, i))
                nx = [z for z in rev[l] if z != cur]
                if not nx: return None
                cur = nx[0]
                if cur == x: break
                other = [(ll, ii) for ll, ii in opt[cur] if ll != l and ll not in used]
                if not other:          # double edge: same length through both piles
                    return None
                l, i = other[0]
            ms.append(m)
        for z, _, _ in ms[0]: seen.add(z)
        comps.append(ms)
    need = c0 - cnt[0]
    if need < 0: return None
    reach = [1]
    for ms in comps:
        k = [sum(i == 0 for _, _, i in m) for m in ms]
        reach.append((reach[-1] << k[0]) | (reach[-1] << k[1]))
    if not (reach[-1] >> need) & 1: return None
    for idx in range(len(comps)-1, -1, -1):
        for m in comps[idx]:
            k = sum(i == 0 for _, _, i in m)
            if need >= k and (reach[idx] >> (need-k)) & 1:
                for x, l, i in m: match[x] = (l, i)
                need -= k; break
        else: return None
    return [(x, match[x][1]) for x in nums]

def test(edges, lab, v, N):
    vals = list(lab.values())
    if len(vals) != N+1 or set(vals) != set(range(N+1)): return 'labels'
    if len(edges) != N or {abs(lab[a]-lab[b]) for a, b in edges} != set(range(1, N+1)): return 'lengths'
    if lab[v] != 0: return 'v'
    return None
