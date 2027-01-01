"""Build the labelling of notes/one_pile.md section 3 for a rooted tree of height <= 3 (root v = node 0),
and check it from scratch.  m = number of nodes other than v.  Returns numbers for the m nodes, with
all numbers in [1, 3m-2] (height <= 2) or [1, 40m/3] (height 3)."""
import random, sys


def build(parent, rng):
    n = len(parent); m = n - 1
    ch = [[] for _ in range(n)]
    for i in range(1, n):
        ch[parent[i]].append(i)
    height = [0] * n
    for i in range(n - 1, 0, -1):
        height[parent[i]] = max(height[parent[i]], height[i] + 1)
    assert all(height[c] <= 2 for c in ch[0]), "height > 3"
    lab = [None] * n; lab[0] = 0
    used = set()                      # numbers given or reserved; one node each

    def give(i, x):
        assert lab[i] is None and x >= 1
        lab[i] = x

    def take(x):
        assert x not in used and x >= 1
        used.add(x)

    # 1. children of v that have children
    deep = [a for a in ch[0] if height[a] == 2]
    shallow = [a for a in ch[0] if height[a] == 1]
    lone = {}                         # node -> its child that gets half its number
    for k, a in enumerate(shallow):
        x = 2 * m + 2 * k; take(x); give(a, x)
        if len(ch[a]) % 2:
            lone[a] = ch[a][0]; take(x // 2); give(ch[a][0], x // 2)
    for k, a in enumerate(deep):
        x = 12 * m + 4 * k; take(x); give(a, x)
        if len(ch[a]) % 2:
            leaves = [b for b in ch[a] if not ch[b]]
            even = [b for b in ch[a] if ch[b] and len(ch[b]) % 2 == 0]
            b = (leaves or even or ch[a])[0]
            lone[a] = b; take(x // 2); give(b, x // 2)
            if len(ch[b]) % 2:        # a path of two below a
                d = ch[b][0]; lone[b] = d; take(x // 4); give(d, x // 4)
    # 2. pairs of grandchildren under a deep a
    for a in deep:
        x = lab[a]
        rest = [b for b in ch[a] if b != lone.get(a)]
        for i in range(0, len(rest), 2):
            b1, b2 = rest[i], rest[i + 1]
            inner = bool(ch[b1] or ch[b2])
            lo = 2 * m if inner else 1
            cand = range(lo, x // 2, 2) if inner else range(1, (x + 1) // 2)

            def forms(y):
                f = [y, x - y]
                for b, z in ((b1, y), (b2, x - y)):
                    if len(ch[b]) % 2:
                        f.append(z // 2)
                return f

            def good(y):
                f = forms(y)
                return len(set(f)) == len(f) and not used.intersection(f)

            y = None
            for _ in range(40):
                z = rng.choice(cand)
                if good(z):
                    y = z; break
            if y is None:
                y = next(z for z in cand if good(z))
            for b, z in ((b1, y), (b2, x - y)):
                take(z); give(b, z)
                if len(ch[b]) % 2:
                    lone[b] = ch[b][0]; take(z // 2); give(ch[b][0], z // 2)
    # 3. pairs of leaves under a grandchild or a shallow child
    for p in [b for a in deep for b in ch[a]] + shallow:
        x = lab[p]
        rest = [c for c in ch[p] if c != lone.get(p)]
        for i in range(0, len(rest), 2):
            free = lambda y: y not in used and x - y not in used and 2 * y != x
            y = None
            for _ in range(40):
                z = rng.randrange(1, (x + 1) // 2)
                if free(z):
                    y = z; break
            if y is None:
                y = next(z for z in range(1, (x + 1) // 2) if free(z))
            for c, z in ((rest[i], y), (rest[i + 1], x - y)):
                take(z); give(c, z)
    # 4. the children of v without children: any unused number
    z = 1
    for a in ch[0]:
        if not ch[a]:
            while z in used:
                z += 1
            take(z); give(a, z)
    return lab, (max(height) if n > 1 else 0)


def check(parent, lab, h):
    m = len(parent) - 1
    nums = lab[1:]
    lens = [abs(lab[i] - lab[parent[i]]) for i in range(1, len(parent))]
    assert lab[0] == 0 and min(nums) >= 1 and len(set(nums)) == m, "numbers"
    assert sorted(nums) == sorted(lens), "lengths differ from numbers"
    top = max(nums)
    assert top <= (3 * m - 2 if h <= 2 else 40 * m / 3), (top, m, h)
    # the tree with the pile: N edges, unused numbers go to new leaves at v
    N = max(top, m)
    pile = [x for x in range(1, N + 1) if x not in set(nums)]
    assert sorted(nums + pile) == list(range(1, N + 1)) == sorted(lens + pile)
    return top


def random_tree(rng, size, h):
    parent = [-1]; depth = [0]
    style = rng.choice(["uniform", "bushy", "thin", "deep"])
    while len(parent) < size:
        cand = [i for i in range(len(parent)) if depth[i] < h]
        if style == "uniform":
            p = rng.choice(cand)
        elif style == "bushy":
            p = rng.choice(cand[: max(1, len(cand) // 8)])
        elif style == "thin":
            p = rng.choice(cand[-3:])
        else:
            p = rng.choice([i for i in cand if depth[i] == max(depth[j] for j in cand)][-5:] + cand[:2])
        parent.append(p); depth.append(depth[p] + 1)
    return parent


if __name__ == "__main__":
    rng = random.Random(1)
    for h, count, lo, hi in [(2, 3000, 2, 60), (2, 60, 500, 2000), (3, 3000, 2, 60), (3, 60, 500, 2000)]:
        worst = 0.0
        for _ in range(count):
            P = random_tree(rng, rng.randint(lo, hi), h)
            lab, ht = build(P, rng)
            worst = max(worst, check(P, lab, ht) / (len(P) - 1))
        print(f"height <= {h}: {count} random trees of {lo}..{hi} nodes built and checked; largest top/m {worst:.2f}")
