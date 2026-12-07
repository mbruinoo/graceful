# Data for the blind-context session: valid objects only, as lists of pairs, no terminology.
import itertools, random
random.seed(7)
def all_valid(n):
    m = n - 1; out = []
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        E = [(pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1)]; par = list(range(n))
        def f(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        ok = True
        for a, b in E:
            ra, rb = f(a), f(b)
            if ra == rb: ok = False; break
            par[ra] = rb
        if ok: random.shuffle(E); out.append(sorted(E, key=lambda e: random.random()))
    return out
print("SIZE 4 (complete list)"); [print(x) for x in all_valid(4)]
print("SIZE 5 (complete list)"); [print(x) for x in all_valid(5)]
print("SIZE 6 (complete list)"); [print(x) for x in all_valid(6)]
for n, k in ((8, 25), (9, 15)):
    print(f"SIZE {n} (random sample of {k})"); [print(x) for x in random.sample(all_valid(n), k)]
