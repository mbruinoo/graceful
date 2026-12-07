# Shadows.  Host = the standard zigzag placement of a caterpillar on H vertices (Rosa's labelling: walk the spine,
# hand out labels alternately from the top and from the bottom).  Shadow = every placement reached from the host by
# removing removable leaves (Lemma LR), in any order.  Which trees on k vertices lie in the shadow of some host?
# usage: shadow.py K HMAX     (targets on k = 8..K vertices, hosts on up to HMAX vertices)
import sys, itertools, networkx as nx
from collections import defaultdict
sys.path.insert(0, '../moves'); sys.path.insert(0, '../overlap')
from core import leaves, defect, remove
from sametree import canon
import overlap as ov
KMIN = 8
if __name__ == "__main__": K, HMAX = int(sys.argv[1]), int(sys.argv[2])
def hosts(H):                       # every caterpillar on H vertices: spine of s >= 2 vertices, leaf counts c_1..c_s, c_1, c_s >= 1
    for s in range(2, H - 1):
        rest = H - s
        for cut in itertools.combinations(range(1, rest + s - 2), s - 3 + 1) if s > 2 else [()]:
            pass
    def comps(total, parts):
        if parts == 1: yield (total,); return
        for x in range(total + 1):
            for r in comps(total - x, parts - 1): yield (x,) + r
    seen = set()
    for s in range(2, H - 1):
        for c in comps(H - s, s):
            if c[0] < 1 or c[-1] < 1 or c[::-1] in seen: continue
            seen.add(c); m = H - 1; lo, hi = 0, m; lab = [0] * s; E = []
            lab[0] = lo; lo += 1; side = 0          # spine vertex i takes from bottom if i even, its neighbours from the top
            for i in range(s):
                nb = c[i] + (1 if i < s - 1 else 0)
                for j in range(nb):
                    if i % 2 == 0: x = hi; hi -= 1
                    else: x = lo; lo += 1
                    E.append((min(lab[i], x), max(lab[i], x)))
                    if j == nb - 1 and i < s - 1: lab[i + 1] = x
            yield tuple(sorted(E))
def graceful(E, n): return sorted(b - a for a, b in E) == list(range(1, n))
found = defaultdict(dict)           # k -> shape -> host size
if __name__ == "__main__":
  for H in range(KMIN + 1, HMAX + 1):
      seen = set(); nh = 0
      for E0 in hosts(H):
          assert graceful(E0, H); nh += 1; st = [(E0, H)]
          while st:
              E, n = st.pop()
              if (E in seen): continue
              seen.add(E)
              if n <= K: found[n].setdefault(canon(E, n), H)
              if n > KMIN:
                  for v in leaves(E, n):
                      if defect(E, v) == 0: st.append((remove(E, v), n - 1))
      print(f"hosts on {H} vertices: {nh} caterpillars, {len(seen)} placements in their shadows", flush=True)
      for k in range(KMIN, min(K, H - 1) + 1):
          tot = unc = cu = 0
          for T in nx.nonisomorphic_trees(k):
              L = ov.legs(T); fam = ov.caterpillar(T) or nx.diameter(T) <= 5 or ov.symmetrical(T) or (L is not None and (len(L) <= 4 or L == list(range(1, len(L) + 1)))) or ov.firecracker(T) or ov.banana(T)
              c = canon(tuple(T.edges()), k) in found[k]; tot += 1; unc += not fam; cu += c and not fam
          print(f"    k={k}: trees {tot}; in a shadow (hosts <= {H}) {len(found[k])} ({100*len(found[k])/tot:.1f}%); of the {unc} trees in no known family, in a shadow: {cu}", flush=True)
