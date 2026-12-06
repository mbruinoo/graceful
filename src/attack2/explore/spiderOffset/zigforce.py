"""Is the long leg of S(L,2,1) always zigzag?  Enumerate ALL valid deals (leaf a, 2-leg b->c, long leg by DFS
returning all walks) and count those whose long leg is not alternating.
Usage: python3 zigforce.py LMIN LMAX"""
import sys
sys.setrecursionlimit(10000)
def walks(nums, free, m):
    out = []
    def dfs(i, pos, path):
        if i == len(nums): out.append(list(path)); return
        w = nums[i]
        for x in (pos + w, pos - w):
            if 1 <= x <= m and x in free:
                free.remove(x); path.append(x); dfs(i + 1, x, path); path.pop(); free.add(x)
    dfs(0, 0, []); return out
def zig(p):
    seq = [0] + p
    return all((seq[i+1] - seq[i]) * (seq[i+2] - seq[i+1]) < 0 for i in range(len(seq) - 2))
for L in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    m = L + 3; tot = nz = 0; ex = None
    for a in range(1, m + 1):
        for b in range(1, m + 1):
            if b == a: continue
            for c in range(1, m + 1):
                w = abs(c - b)
                if c in (a, b) or not (0 < w < b) or w == a: continue
                nums = [x for x in range(m, 0, -1) if x not in (a, b, w)]
                for p in walks(nums, set(range(1, m + 1)) - {a, b, c}, m):
                    tot += 1
                    if not zig(p): nz += 1; ex = (a, b, c, p)
    print("L=%d deals=%d non-zigzag long leg=%d %s" % (L, tot, nz, ex if ex else "")); sys.stdout.flush()
