"""Awkward trees on n nodes, one a line "label|edges". python3 awkward.py N
A centre with several branches of at most three different shapes, chosen from: leaves, legs of 2 or 3, stars (held at their
middle), stars on a stem, double stars, a node with legs of 2; plus double stars of stars (two joined centres)."""
import sys, itertools

def star(a):        # a node with a leaf children
    return ((),) * a

def stem(t, k):
    for _ in range(k):
        t = (t,)
    return t

lib = {"leaf": (), "leg2": stem((), 1), "leg3": stem((), 2)}
for a in (2, 3, 4, 5, 6, 8):
    lib[f"star{a}"] = star(a)
for a in (2, 3, 4):
    lib[f"stem1star{a}"] = stem(star(a), 1)
    lib[f"stem2star{a}"] = stem(star(a), 2)
    lib[f"legs2x{a}"] = (stem((), 1),) * a
for a in (2, 3):
    lib[f"twostars{a}"] = (star(a), star(a))

def size(t):
    return 1 + sum(map(size, t))

def edges(t):
    out, k = [], [0]
    def go(t, v):
        for c in t:
            k[0] += 1
            w = k[0]
            out.append(f"{v}-{w}")
            go(c, w)
    go(t, 0)
    return " ".join(out)

n = int(sys.argv[1])
names = list(lib)
seen = set()
def emit(label, t):
    if t not in seen:
        seen.add(t)
        print(f"{label}|{edges(t)}")

for r in (1, 2, 3):
    for kinds in itertools.combinations(names, r):
        sizes = [size(lib[k]) for k in kinds]
        def counts(i, left):
            if i == r:
                if left == 0:
                    yield ()
                return
            for c in range(1, left // sizes[i] + 1):
                for rest in counts(i + 1, left - c * sizes[i]):
                    yield (c,) + rest
        for cs in counts(0, n - 1):
            if r == 3 and min(cs) == 1 and sorted(cs)[1] == 1:   # three kinds: at least two of them repeated
                continue
            kids = tuple(lib[k] for k, c in zip(kinds, cs) for _ in range(c))
            if len(kids) >= 3 or r == 1:
                emit("+".join(f"{c}x{k}" for k, c in zip(kinds, cs)), tuple(sorted(kids)))
