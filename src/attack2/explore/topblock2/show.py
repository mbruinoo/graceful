"""Show a top block in graph form: for each leg (inner u, outer v) the outer
vertex v points to x = |u-v| (an outer label); '+' means u = v + x (zigzag),
'-' means u = v - x (up move)."""
def graph(legs):
    out = {}
    for u, v in legs:
        x = abs(u - v)
        out[v] = (x, '+' if u == v + x else '-', u)
    # cycles
    seen, cycles = set(), []
    for v in sorted(out):
        if v in seen: continue
        c = []; w = v
        while w not in seen:
            seen.add(w); c.append(w); w = out[w][0]
        cycles.append(c)
    s = []
    for c in cycles:
        s.append(" ".join(f"{w}{out[w][1]}" for w in c))
    return out, s
if __name__ == "__main__":
    import sys
    from solve import solve
    m, k = int(sys.argv[1]), int(sys.argv[2])
    O = None
    if len(sys.argv) > 3:
        p, g, q = map(int, sys.argv[3:6])
        O = set(range(1, p+1)) | set(range(p+g+1, p+g+q+1))
    def ex(M, e, outer):
        if O:
            for x in outer: M.Add(outer[x] == (1 if x in O else 0))
    legs = solve(m, k, extra=ex, time=60)
    print(legs)
    out, s = graph(legs)
    for v in sorted(out): print(v, "->", out[v][0], out[v][1], "inner", out[v][2])
    print(s)
