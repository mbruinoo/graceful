# (Python)
# Straight from the definition, no shortcuts beyond stopping at a repeated label or difference; for small n.
def code(g, v, p=-1):  # name of the tree g rooted at v; equal names = isomorphic
    return "(" + "".join(sorted(code(g, w, v) for w in g[v] if w != p)) + ")"
def trees(n):  # all trees on n >= 1 nodes, as neighbor lists: add a leaf in every place, keep one of each
    if n == 1: return [[[]]]
    T = {}
    for g in trees(n-1):
        for v in range(n-1):
            h = [a[:] for a in g] + [[v]]
            h[v].append(n-1)
            T.setdefault(min(code(h, r) for r in range(n)), h)
    return list(T.values())
def can_be_zero(g, r):  # is there a graceful labeling of g with r labeled 0?
    n = len(g)
    def walk(v, p):
        yield v, p
        for w in g[v]:
            if w != p: yield from walk(w, v)
    order = list(walk(r, None))  # nodes with their parents, parents first
    label = {r: 0}
    def place(i, labels, diffs):  # bit sets of labels and differences not used yet
        if i == n: return True
        v, p = order[i]
        for x in range(n):
            d = abs(x - label[p])
            if labels >> x & 1 and diffs >> d & 1:
                label[v] = x
                if place(i+1, labels & ~(1 << x), diffs & ~(1 << d)): return True
        return False
    return place(1, 2**n - 2, 2**n - 2)
def a(n):
    if n == 0: return 0
    return sum(not all(can_be_zero(g, r) for r in range(n)) for g in trees(n))
if __name__ == "__main__":
    print([a(n) for n in range(11)])  # 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 4
# _[your name]_, Dec 22 2026
