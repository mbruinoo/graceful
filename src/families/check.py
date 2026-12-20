"""Independent chain checker (shares no code with the constructions).
A chain is (edges, start, steps): start = [u, v] the first line (slot 0, slot 1);
each step is a list of one (L) or two (D) pairs (vertex, slot), slots in the NEW line.
Checks: every new vertex is new, is a leaf of the grown subtree hung on an OLD vertex,
and the line is graceful (lengths exactly 1..m-1) after every step; at the end all vertices are used.
Also writes the chain in src/peelreplay/replay.py format."""
def check_chain(edges, start, steps):
    nbr = {}
    for u, v in edges: nbr.setdefault(u, set()).add(v); nbr.setdefault(v, set()).add(u)
    n = len(nbr); assert len(edges) == n - 1
    line = list(start); assert start[1] in nbr[start[0]]
    def grace(line):
        pos = {v: i for i, v in enumerate(line)}
        L = [abs(pos[u] - pos[v]) for u, v in edges if u in pos and v in pos]
        return len(L) == len(line) - 1 and sorted(L) == list(range(1, len(line)))
    assert grace(line)
    for st in steps:
        old = set(line); new = [v for v, _ in st]
        assert all(v not in old for v in new) and len(set(new)) == len(new)
        for v, s in sorted(st, key=lambda t: t[1]): line.insert(s, v)
        for v, s in st:
            assert line[s] == v
            inside = [u for u in nbr[v] if u in old or u in new]
            assert len(inside) == 1 and inside[0] in old, ("not a leaf on an old vertex", v)
        assert grace(line), ("not graceful", line)
    assert len(line) == n
    return line
def replay_text(tag, edges, start, steps):
    n = len(edges) + 1
    out = ["TREE %s %d 0 %s" % (tag, n, ' '.join('%d %d' % e for e in edges)), "START %d %d" % (start[0], start[1])]
    for st in steps: out.append(("L " if len(st) == 1 else "D ") + ' '.join('%d:%d' % (s, v) for v, s in st))
    out.append("END"); return '\n'.join(out)
