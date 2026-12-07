import sys
from hd import solve, sets
def pieces(mp):
    ps = sorted(mp); out = []; cur = [ps[0]]
    for p in ps[1:]:
        if p == cur[-1]+1 and (len(cur) == 1 or mp[p]-mp[cur[-1]] == mp[cur[1]]-mp[cur[0]]) and abs(mp[p]-mp[cur[-1]]) <= 2:
            cur.append(p)
        else: out.append(cur); cur = [p]
    out.append(cur); return out
m, v, T = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
r = solve(m, v, T, minpieces=True)
if not isinstance(r, dict): print(r); sys.exit()
print('m', m, 'v', v, 'q', m+v+1)
for c in pieces(r):
    p0, p1 = c[0], c[-1]; st = (r[c[1]]-r[c[0]]) if len(c) > 1 else 0
    print(f"  p {p0}..{p1} (len {len(c)}) -> x {r[p0]}..{r[p1]} step {st}   diffs {p0-r[p0]}..{p1-r[p1]}")
