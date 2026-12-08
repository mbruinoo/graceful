# Claim C: dmove/REPORT.md "Paths". (1) Z(m) minus both ends, compacted, equals comp Z(m-2), m >= 3.
# (2) the reverse step is a D move (two new points, each a leaf on an old vertex, graceful result);
# (3) it splits into two single insertions (middle point first, then the end point), each graceful.
import sys; from common import graceful
def Z(m): return [j // 2 if j % 2 == 0 else m - j // 2 for j in range(m + 1)]
def comp(s, m): return [m - x for x in s]
def compact(s):
    r = {x: i for i, x in enumerate(sorted(s))}; return [r[x] for x in s]
def edges(s): return [(s[i], s[i + 1]) for i in range(len(s) - 1)]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
bad = 0
for m in range(3, N + 1):
    for big, small in ((Z(m), comp(Z(m - 2), m - 2)), (comp(Z(m), m), Z(m - 2))):
        ok = compact(big[1:-1]) == small and graceful(m, edges(big))
        # end vertex = the one at label 0 or m; middle = the other end
        e0, e1 = big[0], big[-1]
        endv, midv = (e0, e1) if e0 in (0, m) else (e1, e0)
        ok &= endv in (0, m) and midv not in (0, m)
        # intermediate: big minus the end vertex at label 0 / m, compacted
        seq = big[1:] if big[0] == endv else big[:-1]
        inter = compact(seq)
        ok &= graceful(m - 1, edges(inter))
        # inter minus middle leaf compacted is small (possibly reversed sequence)
        seq2 = [x for x in inter if x != inter[seq.index(midv)]]
        ok &= compact(seq2) in (small, small[::-1])
        if not ok: bad += 1; print('BAD', m)
print(f'paths: m = 3..{N}, Z and comp Z: {bad} bad')
for m in range(1, 9):
    s = Z(m); k = 0
    while len(s) > 3: s = compact(s[1:-1]); k += 1
    print(f'  Z({m}) reduces in {k} steps to {s}')
