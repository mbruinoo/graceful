"""Explicit L-only chains for T(a,b,L) = D(a,b) through w plus a bare path w-p1-...-pL.
Vertices: A=0, B=1, w=2, p_i=2+i, x_j=L+2+j (leaves of A), y_j=L+a+2+j (leaves of B).
Case L = 0 mod 3 (any a, b >= 0), g = (L+3)/3:
  1. path Q = A, w, p1, ..., pL as a zigzag line (A at slot 0, w at the top), built by end inserts from pL;
  2. x_1..x_a: each inserted at slot g, hung on A (bracket g);
  3. B inserted at slot 0, hung on w (now the longest bracket);
  4. y_1..y_b: each inserted at the top slot, hung on B.
Case L = 2 mod 3 (any a, b; name the stars so that a <= b), g = (L+4)/3:
  1. the same zigzag of Q = A, w, p1..pL (A at slot 0, w at the top);
  2. B inserted at slot 0, hung on w;
  3. for t = 1..a one TWO-leaf step: x_t at slot g (hung on A) and y_t at slot g+t+1 (hung on B), slots in the new line;
  4. y_{a+1}..y_b: each inserted at the top slot, hung on B.
Case L = 1 mod 3: no construction (open).
Usage: python3 tail.py N LMAX"""
import sys
from check import check_chain, replay_text
def zigzag(path):
    """end-insert chain for a path q_0..q_k with q_0 at slot 0 and q_1 at the top at the end"""
    k = len(path) - 1
    line = [path[k], path[k - 1]]; steps = []
    for s in range(k - 2, -1, -1):
        par = path[s + 1]; slot = 0 if line[-1] == par else len(line)
        steps.append([(path[s], slot)]); line.insert(slot, path[s])
    if line[0] != path[0]:   # mirror the whole chain
        start = line_start = [path[k - 1], path[k]]
        msteps = []; m = 2
        for st in steps:
            (v, s), = st; m += 1; msteps.append([(v, m - 1 - s)])
        return start, msteps
    return [path[k], path[k - 1]], steps
def build(a, b, L):
    A, B, w = 0, 1, 2
    p = [w] + [2 + i for i in range(1, L + 1)]
    X = [L + 2 + j for j in range(1, a + 1)]; Y = [L + a + 2 + j for j in range(1, b + 1)]
    edges = [(A, w), (B, w)] + [(p[i], p[i + 1]) for i in range(L)] + [(A, x) for x in X] + [(B, y) for y in Y]
    if L % 3 == 1: return None
    if L % 3 == 2:
        if a > b: A, B, X, Y = B, A, Y, X; a, b = b, a
        g = (L + 4) // 3; start, steps = zigzag([A] + p); steps.append([(B, 0)])
        for t in range(1, a + 1): steps.append([(X[t - 1], g), (Y[t - 1], g + t + 1)])
        m = L + 3 + 2 * a
        for i, y in enumerate(Y[a:]): steps.append([(y, m + i)])
        return edges, start, steps
    g = (L + 3) // 3; start, steps = zigzag([A] + p)
    steps += [[(x, g)] for x in X]
    m = L + a + 2
    steps.append([(B, 0)])
    for i, y in enumerate(Y): steps.append([(y, m + 1 + i)])
    return edges, start, steps
if __name__ == "__main__":
    N, LM = int(sys.argv[1]), int(sys.argv[2]); ok = 0; none = 0
    for L in range(2, LM + 1):
        for a in range(0, N + 1):
            for b in range(0, N + 1):
                r = build(a, b, L)
                if r is None: none += 1; continue
                check_chain(*r); ok += 1
    print("checked", ok, "chains; no construction for", none, "triples")
    with open("tail.chain", "w") as f:
        for (a, b, L) in [(2, 3, 3), (4, 1, 6), (0, 5, 9), (2, 2, 2), (5, 2, 5), (1, 2, 14), (3, 3, 11), (7, 0, 8)]:
            f.write(replay_text("T%d_%d_%d" % (a, b, L), *build(a, b, L)) + '\n')
