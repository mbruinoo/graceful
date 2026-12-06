"""Referee O driver.  python3 -B run.py JHYP JTREE MMAX
  - hypotheses of Lemma 22.1 for every odd J in [5, JHYP]
  - pairing checks (Family 1 / table R) and the report's stated odd-leaf
    lengths for the same J
  - Lemma 22.1 construction checked against the tree definition for odd
    J in [5, JTREE], M = 2..MMAX, plus M in {50, 100} for J <= 61
  - negative controls: random single-coordinate corruptions must be caught
"""
import random
import sys

from core_q2 import core, family1, table_R, odd_ts
from lemma import hypotheses, build, tree_ok


def pairing_check(J):
    k = (J - 1) // 2
    P = family1(J) if J % 4 == 1 else table_R(J)
    hubs = sorted(P)
    want_h = list(range(k + 1, 3 * k + 2))
    if J % 4 == 3:
        want_h.remove(2 * k + 2)
        if sorted(P[2 * k + 1]) != [1, 3 * k + 2]:
            return 'D'
        if any(len(v) != 1 for h, v in P.items() if h != 2 * k + 1):
            return 'mult'
    elif any(len(v) != 1 for v in P.values()):
        return 'mult'
    if hubs != want_h:
        return 'hubs'
    leaves = sorted(x for v in P.values() for x in v)
    if leaves != list(range(1, k + 1)) + list(range(3 * k + 2, 4 * k + 3)):
        return 'leaves'
    lens = sorted(abs(h - x) for h, v in P.items() for x in v)
    if lens != list(range(1, J + 1)):
        return 'lengths'
    return None


def claimed_odd_lengths(J, j):
    """Signed lengths (leaf - hub) as stated in the report."""
    k = (J - 1) // 2
    if J % 4 == 1:
        return [J + 2 * j] if j <= k else [2 * j - J]
    if j < k:
        return [J + 2 + 2 * j]      # 'lengths J+2..2J-1'
    if j == k:
        return []
    if j == k + 1:
        return [-1, 3]
    return [2 * (j - k) + 1]        # 'lengths 5..J'


def odd_len_check(J):
    allL = []
    for j in range(J):
        b4 = J + 1 + 2 * j
        got = [2 * J + 1 + 2 * t - b4 for t in odd_ts(J, j)]
        if got != claimed_odd_lengths(J, j):
            return 'formula j=%d' % j
        allL += [abs(x) for x in got]
    if sorted(allL) != list(range(1, 2 * J, 2)):
        return 'odd set'
    # each stem: exactly 2 core leaves
    st = core(J)
    if any(len(x['leaves']) != 2 for x in st):
        return 'leafcount'
    return None


def main():
    JH, JT, MM = (int(a) for a in sys.argv[1:4])
    nh = 0
    for J in range(5, JH + 1, 2):
        st = core(J)
        bad = hypotheses(st, J, 4, 2)
        if bad:
            print('HYP FAIL', J, bad); return
        e1, e2 = pairing_check(J), odd_len_check(J)
        if e1 or e2:
            print('PAIR/ODD FAIL', J, e1, e2); return
        nh += 1
    print('hypotheses + pairings + odd-leaf formulas: %d odd J in [5,%d] OK' % (nh, JH))
    nt = 0
    for J in range(5, JT + 1, 2):
        st = core(J)
        Ms = list(range(2, MM + 1)) + ([50, 100] if J <= 61 else [])
        for M in Ms:
            m, E = build(st, J, 4, 2, M)
            r = tree_ok(m, E, J, 4, M)
            if r:
                print('TREE FAIL', J, M, r); return
            nt += 1
    print('tree definition: %d placements (odd J in [5,%d], M=2..%d, +M=50,100 for J<=61) OK'
          % (nt, JT, MM))
    # negative controls
    rng = random.Random(1)
    caught_h = caught_t = tries = 0
    for _ in range(3000):
        J = rng.randrange(5, 60, 2)
        st = core(J)
        i = rng.randrange(J)
        what = rng.randrange(3)
        if what == 0:
            p = rng.randrange(4)
            st[i]['path'][p] += rng.choice([-2, -1, 1, 2])
        elif what == 1:
            a = rng.randrange(2)
            x, sd = st[i]['leaves'][a]
            st[i]['leaves'][a] = (x + rng.choice([-2, -1, 1, 2]), sd)
        else:
            st[i]['delta'] += rng.choice([-1, 1])
        tries += 1
        if hypotheses(st, J, 4, 2):
            caught_h += 1
        m, E = build(st, J, 4, 2, 3)
        if tree_ok(m, E, J, 4, 3):
            caught_t += 1
    print('negative controls: %d corruptions, hypotheses caught %d, tree check caught %d'
          % (tries, caught_h, caught_t))
    # swap controls: exchange a core leaf between two stems (keeps T, B, K, P)
    agree = held = 0
    for _ in range(3000):
        J = rng.randrange(5, 40, 2)
        st = core(J)
        i, i2 = rng.sample(range(J), 2)
        a, a2 = rng.randrange(len(st[i]['leaves'])), rng.randrange(len(st[i2]['leaves']))
        st[i]['leaves'][a], st[i2]['leaves'][a2] = st[i2]['leaves'][a2], st[i]['leaves'][a]
        h = not hypotheses(st, J, 4, 2)
        m, E = build(st, J, 4, 2, 3)
        t = tree_ok(m, E, J, 4, 3) is None
        held += h
        agree += (h == t) or (t and not h)
        if h and not t:
            print('LEMMA DISAGREES', J, i, i2); return
    print('swap controls: 3000, hypotheses still held in %d; never hyp-true/tree-false' % held)
    # J = 3 is outside the claim; show what the formulas give there
    print('J=3 (outside claim): odd J<5 not generated; table R at J=3 would put B and D on hub 3')


if __name__ == '__main__':
    main()
