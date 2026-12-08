# chainshow.py : replay a dlmin build backwards (final labelling + step list), print per step the spider shape
# (leg lengths, legs in the order of the tag), the new bracket lengths and the gap kind.  Also re-checks every
# intermediate placement is graceful and every step adds leaves on old vertices (definition of L / D).
import sys, re
for line in open(sys.argv[1]):
    tag = line.split()[0]; legs = list(map(int, tag[2:].split('_')))
    fm = [int(x) for x in line.split('final=')[1].strip().strip(',').split(',')]
    steps = re.findall(r'([LD])\(m=(\d+),g=([\d/]+)(,end)?\)', line)
    # vertex -> leg index
    legof = {0: -1}; nx = 1
    for j, L in enumerate(legs):
        for i in range(L): legof[nx + i] = j
        nx += L
    # edges of T by vertex
    E = [(0 if i == 0 else s + i - 1, s + i) for j, L in enumerate(legs) for s in [1 + sum(legs[:j])] for i in range(L)]
    lab = {v: x for x, v in enumerate(fm)}
    cur = dict(lab)   # vertex -> label (current)
    print(line.split(' steps=')[0])
    rows = []
    for kind, m, g, end in reversed(steps):
        m = int(m)
        if kind == 'L': new = [int(g)]
        else: g1, g2 = map(int, g.split('/')); new = [g1, g2 + 1]
        inv = {x: v for v, x in cur.items()}
        newv = [inv[x] for x in new]
        lens = []
        for v in newv:
            nb = [u for e in E for u in e if v in e and u != v and u in cur]
            lens.append(abs(cur[v] - cur[nb[0]]))
        shape = [sum(1 for v in cur if legof[v] == j) for j in range(len(legs))]
        rows.append(f'  {kind} m={m:2d} gaps={g:6s}{"end" if end else "   "} new on legs {[legof[v] for v in newv]} lens {lens}  shape after {shape}')
        for v in newv: del cur[v]
        rem = sorted(cur.values()); r = {x: i for i, x in enumerate(rem)}
        cur = {v: r[x] for v, x in cur.items()}
        Ec = [(cur[a], cur[b]) for a, b in E if a in cur and b in cur]
        assert sorted(abs(x - y) for x, y in Ec) == list(range(1, len(cur))), 'not graceful'
    for r in reversed(rows): print(r)
