"""Exhaustive gap search along a FIXED vertex order (used to find patterns, not as evidence).
order: list of steps; each step is a list of (vertex, parent) of length 1 (L) or 2 (D).
A line is a list of vertices by slot. Returns the list of lines after each step, or None."""
def graceful(line, par):
    pos = {v: i for i, v in enumerate(line)}
    ls = sorted(abs(pos[v] - pos[p]) for v, p in par.items() if v in pos and p in pos)
    return ls == list(range(1, len(line)))
def search(start, steps, par, first=False):
    out = []
    def rec(line, k, hist):
        if k == len(steps):
            out.append(hist); return first
        st = steps[k]; m = len(line)
        if len(st) == 1:
            (v, p), = st
            for g in range(m + 1):
                nl = line[:g] + [v] + line[g:]
                if graceful(nl, par) and rec(nl, k + 1, hist + [nl]): return True
        else:
            (v1, p1), (v2, p2) = st
            for g1 in range(m + 1):
                for g2 in range(m + 2):
                    if g2 == g1: continue
                    nl = line[:]; nl.insert(g1, v1); nl.insert(g2, v2)
                    if graceful(nl, par) and rec(nl, k + 1, hist + [nl]): return True
        return False
    rec(start, 0, [start])
    return out
