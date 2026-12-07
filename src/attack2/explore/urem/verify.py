# verify.py INPUT OUTPUT : independent check of every "yes" witness (graceful, and leaf v removable by Lemma LR)
import sys
ins = [l.split() for l in open(sys.argv[1]) if l.strip()]; outs = [l.split() for l in open(sys.argv[2]) if l.strip()]
assert len(ins) == len(outs); ok = bad = unk = 0
for a, b in zip(ins, outs):
    v, n = int(a[0]), int(a[1]); E = [(int(a[i]), int(a[i + 1])) for i in range(2, len(a), 2)]
    assert b[0] == a[0] and b[1] == a[1] and len(E) == n - 1
    if b[2] != 'yes': unk += 1; continue
    lab = list(map(int, b[b.index('labels') + 1:])); m = n - 1
    good = sorted(lab) == list(range(n)) and sorted(abs(lab[x] - lab[y]) for x, y in E) == list(range(1, n))
    deg = sum(1 for x, y in E if v in (x, y)); good &= deg == 1
    R = [abs(lab[x] - lab[y]) for x, y in E if v in (x, y)][0]; X = lab[v]
    over = sorted(abs(lab[x] - lab[y]) for x, y in E if min(lab[x], lab[y]) < X < max(lab[x], lab[y]))
    good &= over == list(range(R + 1, m + 1))
    ok += good; bad += not good
print(f'{sys.argv[2]}: verified yes {ok}, bad {bad}, unknown {unk}')
