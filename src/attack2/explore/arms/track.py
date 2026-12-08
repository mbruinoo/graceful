# Replay a cvsearch witness keeping vertex identities; print queues at each run start, roles, usable gaps.
import sys
def usable(lab, E, g):
    m = len(E); C = [abs(lab[a]-lab[b]) for a, b in E if min(lab[a], lab[b]) <= g-1 and max(lab[a], lab[b]) >= g]
    r = m + 1 - len(C)
    if C and min(C) != r: return None
    return r
class P:
    def __init__(s):
        s.lab = {0: 0, 1: 1}; s.E = [(0, 1)]; s.nv = 2
    def m(s): return len(s.E)
    def at(s, x):
        for v, l in s.lab.items():
            if l == x: return v
        return None
    def ins(s, g, t_label):
        r = usable(s.lab, s.E, g); assert r is not None
        assert t_label in (g - r, g + r - 1), (g, r, t_label)
        t = s.at(t_label); assert t is not None
        for v in s.lab:
            if s.lab[v] >= g: s.lab[v] += 1
        v = s.nv; s.nv += 1; s.lab[v] = g; s.E.append((t, v))
        ds = sorted(abs(s.lab[a]-s.lab[b]) for a, b in s.E); assert ds == list(range(1, len(s.E)+1))
        return v
def parse(wit):
    parts = wit.split('|run'); seed = parts[0]; runs = []
    for p in parts[1:]:
        head, word = p.split(' word=')
        g = int(head.split('gap=')[1].split()[0]); r = int(head.split(' r=')[1].split()[0])
        runs.append((g, r, word.strip()))
    return seed, runs
def main():
    for line in sys.stdin:
        f = line.split(None, 3)
        if len(f) < 4 or 'runs=-1' in line: continue
        tag, wit = f[0], f[3].strip()
        seed, runs = parse(wit); p = P()
        for ch in seed:
            m = p.m()
            if ch == 'T': p.ins(m + 1, 0)
            else: p.ins(0, m)
        print(tag)
        for g, r, word in runs:
            m = p.m(); inv = {l: v for v, l in p.lab.items()}
            L = [inv.get(x, '*') for x in range(g - r, g)]
            R = [inv.get(x, '*') for x in range(g + r - 1, g - 1, -1)]
            print(f'  run gap={g} r={r} word={word}  leftQ(far->near)={L}  rightQ(far->near)={R}')
            for ch in word:
                r2 = usable(p.lab, p.E, g); assert r2 == r
                p.ins(g, g - r if ch == 'a' else g + r - 1)
                if ch == 'b': g += 1
            us = [(x, usable(p.lab, p.E, x)) for x in range(0, p.m() + 2) if usable(p.lab, p.E, x) is not None]
            print('    usable after:', us)
        deg = {}
        for a, b in p.E: deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
        inv = {l: v for v, l in p.lab.items()}
        print('  final labels->vertex:', ' '.join(f'{x}:{inv[x]}(d{deg[inv[x]]})' for x in range(p.m() + 1)))
        print('  edges:', ' '.join(f'{a}-{b}' for a, b in p.E))
main()
