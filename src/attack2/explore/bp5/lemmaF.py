# lemmaF.py: brute-force check of the frame lemmas at the cell level.  For each K, start from the frame
# (bp4 Lemma F for J = 4K+3, bp5 frame E for J = 4K+2), compute directly from the definitions
#   * the domino cells (all cells of [1, 2J] not in P = {3,4,5}, Q or the frame; must be runs (2u+1, 2u+2)),
#   * the shifts left for dominoes (T \ {0, 1} minus the frame shifts; T = hub shifts H - J of the top),
#   * the target set M' = {0} u [2, 2J] minus the images of P, Q and the frame (must be runs of even
#     length; its dominoes (y, y+1) are then forced),
#   * that the minima are B0 = {1, 3, 6} u odd[7, 2J-1],
# and compares the resulting index sets with kinds.py.  usage: python3 lemmaF.py Kmax
import sys
from kinds import sets


def T_of(J):
    k = J // 2
    if J % 4 == 3: return list(range(-k, k + 1))                       # Family 3: H = [k+1, 3k+1]
    return [-(k + 1)] + list(range(-(k - 1), -1)) + list(range(0, k + 1))  # Family 4


def derive(K, kind):
    if kind == "J3":
        J = 4 * K + 3; k = 2 * K + 1; Q = 3 * k + 4
        frame = [(6, 8, -6), (7, k + 7, k - 5), (k + 6, 3 * k + 5, -(k - 4))]
    else:
        J = 4 * K + 2; k = 2 * K + 1; Q = 4 * k - 5
        frame = [(6, 8, -6), (7, k + 5, k - 3), (k + 4, 4 * k - 4, -(k - 2))]
    N = 2 * J
    used = {3, 4, 5, Q} | {x for b, l, t in frame for x in (b, l)}
    assert len(used) == 4 + 6
    dom = sorted(set(range(1, N + 1)) - used)
    assert all(dom[2 * i] % 2 == 1 and dom[2 * i + 1] == dom[2 * i] + 1 for i in range(len(dom) // 2)) and len(dom) % 2 == 0
    U = [(dom[2 * i] - 1) // 2 for i in range(len(dom) // 2)]
    mins = sorted([dom[2 * i] for i in range(len(dom) // 2)] + [3, Q] + [b for b, l, t in frame])
    assert mins == sorted([1, 3, 6] + list(range(7, N, 2))), "B0"
    assert all(l > b for b, l, t in frame)
    T = T_of(J); assert len(T) == J
    rest = sorted(set(T) - {0, 1} - {t for b, l, t in frame}); assert len(rest) == len(T) - 2 - 3
    img = [3, 4, 5, Q + 1] + [x + t for b, l, t in frame for x in (b, l)]
    Mset = set([0] + list(range(2, N + 1)))
    assert len(set(img)) == len(img) and set(img) <= Mset
    Mp = sorted(Mset - set(img))
    runs = []; cur = [Mp[0]]
    for x in Mp[1:]:
        if x == cur[-1] + 1: cur.append(x)
        else: runs.append(cur); cur = [x]
    runs.append(cur)
    assert all(len(r) % 2 == 0 for r in runs), "M' runs even"
    ys = [r[j] for r in runs for j in range(0, len(r), 2)]
    Vo = sorted(y // 2 for y in ys if y % 2 == 0); Ve = sorted((y - 1) // 2 for y in ys if y % 2 == 1)
    Do = sorted((t + 1) // 2 for t in rest if t % 2 == 1); De = sorted(t // 2 for t in rest if t % 2 == 0)
    return sorted(U), Vo, Do, Ve, De


if __name__ == "__main__":
    Kmax = int(sys.argv[1])
    for kind, K1 in (("J3", 5), ("J2", 3)):
        bad = [K for K in range(K1, Kmax + 1) if derive(K, kind) != tuple(sets(K, kind))]
        print(kind, f"K = {K1}..{Kmax}", "frame lemma data == kinds.py" if not bad else f"MISMATCH at {bad}")
