"""2.3 converse: for every (a,b,d,j) allowed by the rule, build the labelling of the report's construction
and verify it from the definition. Also test, arithmetically, whether 'a or b' can be replaced by 'b'
(i.e. whether the larger star can always take label m)."""
import sys

S = int(sys.argv[1]) if len(sys.argv) > 1 else 200


def build(a, b, d, j, ystar):
    """ystar = number of leaves of the centre at y (must be m/d-2+j); returns edge list of labels."""
    m = a + b + 2
    y = m - d
    stair = [k * d for k in range(1, m // d - 1)]  # d,2d,...,y-d (empty when d = m/2)
    cells = list(range(y + 1, m))  # (y, m), d-1 cells
    U = []
    jj = j
    if d % 2 == 0 and j % 2 == 1:
        U.append(m - d // 2)
        jj -= 1
    i = 0
    while jj > 0:
        z = cells[i]
        U += [z, m + y - z]
        jj -= 2
        i += 1
    Z = stair + U
    assert len(Z) == ystar and len(set(Z)) == len(Z)
    W = [x for x in range(1, m) if x != y and x not in Z]
    edges = [(0, m), (0, y)] + [(y, z) for z in Z] + [(m, z) for z in W]
    return edges


def graceful(edges, m):
    labs = sorted({x for e in edges for x in e})
    return labs == list(range(m + 1)) and sorted(abs(x - y) for x, y in edges) == list(range(1, m + 1))


built = bad = 0
only_a = []
for s in range(2, S + 1):
    for b in range(1, s // 2 + 1):
        a = s - b
        m = s + 2
        hit_a = hit_b = False
        for d in range(1, m // 2 + 1):
            if m % d:
                continue
            for j in range(d):
                if d % 2 and j % 2:
                    continue
                t = m // d - 2 + j
                for cnt in {a, b}:
                    if t == cnt:
                        if cnt == a:
                            hit_a = True
                        if cnt == b:
                            hit_b = True
                        if s <= 60:
                            e = build(a, b, d, j, cnt)
                            built += 1
                            if not graceful(e, m):
                                bad += 1
                                print("BAD", a, b, d, j)
        if hit_a and not hit_b:
            only_a.append((a, b))
print(f"constructions built (a+b<=60): {built}, not graceful: {bad}")
print(f"a+b<={S}: cases where only the larger star can sit at y (smaller must take m): {len(only_a)}; first few {only_a[:10]}")
