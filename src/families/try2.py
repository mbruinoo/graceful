from check import check_chain
from tail import zigzag
def build2(a, b, L, variant=0):
    A, B, w = 0, 1, 2
    p = [w] + [2 + i for i in range(1, L + 1)]
    X = [L + 2 + j for j in range(1, a + 1)]; Y = [L + a + 2 + j for j in range(1, b + 1)]
    edges = [(A, w), (B, w)] + [(p[i], p[i + 1]) for i in range(L)] + [(A, x) for x in X] + [(B, y) for y in Y]
    start, steps = zigzag([A] + p); steps.append([(B, 0)])
    g = (L + 4) // 3; c = min(a, b)
    for t in range(1, c + 1): steps.append([(X[t - 1], g), (Y[t - 1], g + t + 1)])
    return edges, start, steps
for L in range(2, 30, 3):
    bad = []
    for a in range(0, 8):
        try: check_chain(*build2(a, a, L))
        except AssertionError: bad.append(a)
    print(L, bad)
