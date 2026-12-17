# pathgrow.py C : all L+D-buildable graceful path placements (as label sequences, up to reversal) for paths up to C
# vertices, by reverse peeling from the definition: a sequence is buildable iff removing one end (or both ends, or
# ... any 1 or 2 leaves = ends) and compressing gives a buildable graceful sequence. Done forward by trying every
# insertion of one new end label (L) or two (D: both ends, or two labels at one end is impossible: leaves only).
import sys, json
C = int(sys.argv[1])
def graceful(seq):
    m = len(seq) - 1
    return sorted(seq) == list(range(m + 1)) and sorted(abs(a - b) for a, b in zip(seq, seq[1:])) == list(range(1, m + 1))
def norm(s): return min(tuple(s), tuple(reversed(s)))
def ins(s, g):  # open label g
    return [z + (z >= g) for z in s]
level = {2: {(0, 1)}}
for c in range(3, C + 1):
    S = set()
    for s in level[c - 1]:
        for g in range(c):
            t = ins(s, g)
            for new in ([g] + t, t + [g]):
                if graceful(new): S.add(norm(new))
    if c - 2 >= 2:
        for s in level[c - 2]:
            for g1 in range(c - 1):
                for g2 in range(g1, c - 1):
                    t = [z + (z >= g1) + (z >= g2) for z in s]
                    for x, y in ((g1, g2 + 1), (g2 + 1, g1)):
                        new = [x] + t + [y]
                        if graceful(new): S.add(norm(new))
    level[c] = S
    ends = sorted(set(s[0] for s in S) | set(s[-1] for s in S))
    print(c, len(S), "end labels:", ends, flush=True)
json.dump({c: sorted(map(list, v)) for c, v in level.items() if c >= 20}, open("paths_LD.json", "w"))
with open("paths_all.txt", "w") as f:
    for c, v in sorted(level.items()):
        for s in sorted(v):
            f.write("%d %s\n" % (c, " ".join(map(str, s)))); f.write("%d %s\n" % (c, " ".join(map(str, reversed(s)))))
