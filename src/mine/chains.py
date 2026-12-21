# chains.py: replay stored rows of kind `chain` (out/chains.jsonl) and tabulate, per step: move kind, class of the parent (E end, C length-1 bracket under a common gap, B buried),
# how many buried dots wait, the deepest branch missing below one, whether Q holds.   python3 chains.py [out/chains.jsonl]
import json, sys, collections as co
sys.setrecursionlimit(10000)
rows = [json.loads(l) for l in open(sys.argv[1] if len(sys.argv) > 1 else 'out/chains.jsonl') if l.startswith('{')]
kinds, par, wait, deep, q, forced = [co.Counter() for _ in range(6)]; steps = 0; per = []
for r in rows:
    A = co.defaultdict(set)
    for e in r['tree'].split():
        a, b = map(int, e.split('-')); A[a].add(b); A[b].add(a)
    def size(x, p): return 1 + sum(size(y, x) for y in A[x] if y != p)
    def high(x, p): return 1 + max([high(y, x) for y in A[x] if y != p], default=0)
    line = []; mw = md = nq = 0
    def look():
        m = len(line); pos = {v: i for i, v in enumerate(line)}; br = [(min(pos[a], pos[b]), max(pos[a], pos[b])) for a in line for b in A[a] if b in pos and a < b]
        lo, hi = max(a for a, b in br), min(b for a, b in br); sp = {line[0], line[-1]}
        if lo < hi: sp |= {line[i] for a, b in br if b - a == 1 for i in (a, b)}
        dem = {v: sum(size(y, v) for y in A[v] if y not in pos) for v in line}; dep = {v: max([high(y, v) for y in A[v] if y not in pos], default=0) for v in line}
        return pos, br, lo < hi, sp, dem, dep
    for mv in r['data']['moves']:
        if line:
            pos, br, com, sp, dem, dep = look(); ends = {line[0], line[-1]}
            kinds['one leaf' if len(mv) == 1 else ('two leaves, same parent' if mv[0][2] == mv[1][2] else 'two leaves, path' if mv[0][0] == mv[1][2] or mv[1][0] == mv[0][2] else 'two leaves, two parents')] += 1; steps += 1
            for x, i, p in mv: par['E' if p in ends else 'C' if p in sp else 'B' if p in pos else 'new'] += 1
            w = sum(1 for v in line if v not in sp and dem[v]); d = max([dep[v] for v in line if v not in sp], default=0); wait[w] += 1; deep[d] += 1; mw = max(mw, w); md = max(md, d)
            Q = max(dem.values()); ok = any(dem[v] == Q for v in ends); q[ok] += 1; nq += not ok
        if line and len(mv) == 2:      # could one of the two go in alone first (a graceful halfway line)?
            def ok(M):
                ps = {v: i for i, v in enumerate(M)}; return sorted(abs(ps[a] - ps[b]) for a in M for b in A[a] if b in ps and a < b) == list(range(1, len(M)))
            after = line[:]
            for x, i, p in sorted(mv, key=lambda t: t[1]): after.insert(i, x)
            alone = any(ok([v for v in after if v != t[0]]) for t in mv); anyone = any(ok(line[:g] + [y] + line[g:]) for v in line for y in A[v] if y not in pos for g in range(len(line) + 1))
            forced['splits into two single inserts' if alone else 'true pair, though some single insert was open' if anyone else 'true pair, no single insert open at all'] += 1
        for x, i, p in sorted(mv, key=lambda t: t[1]): line.insert(i, x)
    assert line == r['data']['line'], 'replay'; per.append((mw, md, nq))
print(len(rows), 'chains,', steps, 'moves, every replay ends on the stored line')
for n, c in (('move', kinds), ('parent', par), ('buried dots waiting', wait), ('deepest branch below a buried dot', deep), ('two-leaf moves', forced), ('Q holds', q)): print(n, dict(sorted(c.items(), key=lambda t: str(t[0]))))
print('per chain (most buried waiting, deepest, lines without Q):', *sorted(per))
