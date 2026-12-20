from check import check_chain
from tail import zigzag
def build4(a, b, L, g, d, order):
    A, B, w = 0, 1, 2
    p = [w] + [2 + i for i in range(1, L + 1)]
    X = [L + 2 + j for j in range(1, a + 1)]; Y = [L + a + 2 + j for j in range(1, b + 1)]
    edges = [(A, w), (B, w)] + [(p[i], p[i + 1]) for i in range(L)] + [(A, x) for x in X] + [(B, y) for y in Y]
    start, steps = zigzag([A] + p); steps.append([(B, 0)])
    U, V = (X, Y) if order == 0 else (Y, X)
    for t in range(1, a + 1): steps.append([(U[t - 1], g), (V[t - 1], g + t + d)])
    return edges, start, steps
for L in (4, 7, 10, 13, 16):
    res = []
    for g in range(1, L + 3):
        for d in range(-3, L + 3):
            for o in (0, 1):
                good = 0
                for a in range(1, 5):
                    try: check_chain(*build4(a, a, L, g, d, o)); good += 1
                    except (AssertionError, IndexError): break
                if good == 4: res.append((g, d, o))
    print(L, res)
