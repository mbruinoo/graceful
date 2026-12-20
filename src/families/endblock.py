"""T(a,b,L) for |a-b| in {0, 2} and EVERY L >= 0 (so in particular L = 1 mod 3): build the double star D(a,b)
on a line with w at slot 0, then grow the path w-p1-...-pL by end inserts (caterpillar runs of length 1).
Vertices as in tail.py: A=0, B=1, w=2, p_i=2+i, x_j=L+2+j (leaves of A), y_j=L+a+2+j (leaves of B).
Case a = b:  start [w, A]; B at slot 1 (w B A); for t = 1..a one D step: x_t at slot 1, y_t at slot t+2.
             Line after t steps: w x^t B y^t A.
Case b = a+2 (a = b+2: swap the names A, B): start [w, B]; A at slot 1 (w A B); D step y_1 at 1, y_2 at 3 (w y A y B);
             for t = 1..a one D step: y_{t+2} at slot 1, x_t at slot 2.  Line after t steps: w (y x)^t y A y B.
Then p_1 at the top slot (hung on w at slot 0), p_2 at slot 0, p_3 at the top, ... alternating.
Usage: python3 endblock.py N LMAX   (checks a, b <= N with |a-b| in {0,2}, 0 <= L <= LMAX)"""
import sys
from check import check_chain, replay_text
def build(a, b, L):
    A, B, w = 0, 1, 2
    p = [w] + [2 + i for i in range(1, L + 1)]
    X = [L + 2 + j for j in range(1, a + 1)]; Y = [L + a + 2 + j for j in range(1, b + 1)]
    edges = [(A, w), (B, w)] + [(p[i], p[i + 1]) for i in range(L)] + [(A, x) for x in X] + [(B, y) for y in Y]
    if a == b:
        start = [w, A]; steps = [[(B, 1)]]
        for t in range(1, a + 1): steps.append([(X[t - 1], 1), (Y[t - 1], t + 2)])
    elif abs(a - b) == 2:
        if a > b: A, B, X, Y = B, A, Y, X; a, b = b, a
        start = [w, B]; steps = [[(A, 1)], [(Y[0], 1), (Y[1], 3)]]
        for t in range(1, a + 1): steps.append([(Y[t + 1], 1), (X[t - 1], 2)])
    else:
        return None
    m = 3 + a + b                      # dots on the line; w on slot 0, the other end is the last vertex added
    for i in range(1, L + 1):          # p_i hangs on p_{i-1}, which sits on an end slot
        steps.append([(p[i], m if i % 2 == 1 else 0)]); m += 1
    return edges, start, steps
if __name__ == "__main__":
    N, LM = int(sys.argv[1]), int(sys.argv[2]); ok = 0
    for L in range(0, LM + 1):
        for a in range(0, N + 1):
            for b in range(0, N + 1):
                r = build(a, b, L)
                if r is None: continue
                check_chain(*r); ok += 1
    print("checked", ok, "chains, all graceful at every step")
    with open("endblock.chain", "w") as f:
        for (a, b, L) in [(2, 2, 4), (3, 3, 7), (1, 3, 4), (4, 2, 10), (0, 2, 13), (5, 5, 1)]:
            f.write(replay_text("T%d_%d_%d" % (a, b, L), *build(a, b, L)) + '\n')
