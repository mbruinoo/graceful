"""Referee I checker for m1hook/REPORT.md.

usage: python3 check.py JMAX
For every J <= JMAX with J = 3 mod 4 (J >= 7) or J = 2 mod 4 (J >= 10):
  (a) the four pairing conditions of the report, directly;
  (b) the full tree S(J,2,1) against the definition of a growth placement
      (labels 0..3J once, lengths 1..3J once, edges added longest-first each
      bring exactly one fresh vertex) -- not via Theorem 7 -- and, separately,
      strict decrease away from label 0 (Theorem 7).
Also tries the formulas just outside the stated ranges and runs a mutation test.
"""
import random
import sys

from families import family


def sets(J):
    L = set(range(1, 2 * J)) | {2 * J + 1}
    E = {J} | set(range(J + 2, 2 * J + 1))
    D = sorted(list(range(1, J)) + [J + 1])
    return L, E, D


def pairing_errors(J, H, slot, leaf):
    L, E, D = sets(J)
    err = []
    if len(H) != J:
        err.append("|H| != J")
    if not H <= L:
        err.append("H not in L")
    sh = [h for h, _ in slot]
    if len(sh) != len(set(sh)) or set(sh) != H:
        err.append("slot hubs != H")
    se = [e for _, e in slot]
    if len(se) != len(set(se)) or set(se) != E:
        err.append("slots != E")
    if sorted(e - h for h, e in slot) != D:
        err.append("d != D")
    lh = [h for h, _ in leaf]
    if len(lh) != len(set(lh)) or set(lh) != H:
        err.append("leaf hubs != H")
    lf = [f for _, f in leaf]
    if len(lf) != len(set(lf)) or set(lf) != L - H:
        err.append("leaves != L-H")
    if sorted(abs(f - h) for h, f in leaf) != list(range(1, J + 1)):
        err.append("leaf lengths != 1..J")
    if sum(H) != J * J - 2:
        err.append("sum H != J^2-2")
    return err


def legs(J, slot, leaf):
    e = dict(slot)
    f = dict(leaf)
    return [(J + e[h], h, f[h]) for h in e if h in f]


def tree_errors(J, lg, mutate=None):
    """lg: list of (mid, hub, leaf). Centre is label 0."""
    m = 3 * J
    labels = [0] + [x for leg in lg for x in leg]
    if mutate:
        labels = mutate(labels)
    centre = labels[0]
    vl = labels[1:]
    edges = []
    for i in range(len(lg)):
        a, b, c = vl[3 * i:3 * i + 3]
        edges += [(centre, a), (a, b), (b, c)]
    err = []
    if len(lg) != J:
        err.append("not J legs")
    if sorted(labels) != list(range(m + 1)):
        err.append("labels not 0..m")
        return err
    lens = [abs(u - v) for u, v in edges]
    if sorted(lens) != list(range(1, m + 1)):
        err.append("lengths not 1..m")
        return err
    # definition: longest first, each new edge has exactly one fresh endpoint
    order = sorted(edges, key=lambda uv: -abs(uv[0] - uv[1]))
    seen = set(order[0])
    for u, v in order[1:]:
        if (u in seen) + (v in seen) != 1:
            err.append("growth fails at length %d" % abs(u - v))
            break
        seen.add(u)
        seen.add(v)
    # Theorem 7 form, rooted at label 0 = centre
    if centre != 0:
        err.append("centre not at 0")
    for i in range(len(lg)):
        a, b, c = vl[3 * i:3 * i + 3]
        if not (abs(a - centre) > abs(b - a) > abs(c - b)):
            err.append("no decrease on leg %d" % i)
            break
    return err


def full(J):
    H, slot, leaf = family(J)
    pe = pairing_errors(J, H, slot, leaf)
    te = tree_errors(J, legs(J, slot, leaf)) if not pe else ["(skipped)"]
    return pe, te


def main():
    JMAX = int(sys.argv[1])
    n = bad = 0
    for J in range(7, JMAX + 1):
        if J % 4 == 3 or (J % 4 == 2 and J >= 10):
            n += 1
            pe, te = full(J)
            if pe or te:
                bad += 1
                print("FAIL", J, pe, te)
    print("in-range: %d values of J in [7,%d], %d failures" % (n, JMAX, bad))

    # just outside the stated ranges
    for J in (3, 6, 2):
        try:
            H, slot, leaf = family(J)
            print("outside J=%d:" % J, pairing_errors(J, H, slot, leaf))
        except Exception as ex:  # noqa
            print("outside J=%d: exception %r" % (J, ex))

    # mutation test: swap two labels in a valid placement, must be rejected
    rnd = random.Random(1)
    rej = tot = 0
    for _ in range(2000):
        J = rnd.choice([j for j in range(7, 200) if j % 4 == 3 or (j % 4 == 2 and j >= 10)])
        H, slot, leaf = family(J)
        lg = legs(J, slot, leaf)

        def mut(lab):
            lab = lab[:]
            i, j = rnd.sample(range(len(lab)), 2)
            lab[i], lab[j] = lab[j], lab[i]
            return lab
        tot += 1
        rej += bool(tree_errors(J, lg, mut))
    print("mutation: %d of %d swaps rejected" % (rej, tot))


if __name__ == "__main__":
    main()
