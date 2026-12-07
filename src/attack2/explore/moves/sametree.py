# Jumps that keep the SAME tree.  For each tree T: G_T = graph on the graceful placements of T, joined when one bracket
# jump turns one into the other (so the jump keeps the tree shape).  Free = has a removable leaf (Lemma LR).
# Per n: components of G_T, components with no free placement ("sealed"), and same-tree jumps needed to become free.
import sys, itertools
from collections import Counter, defaultdict
from core import tree, leaves, defect
def canon(E, n):
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    deg = [len(x) for x in adj]; lv = [v for v in range(n) if deg[v] <= 1]; left = n
    while left > 2:
        left -= len(lv); nx = []
        for v in lv:
            for w in adj[v]:
                deg[w] -= 1
                if deg[w] == 1: nx.append(w)
        lv = nx
    def enc(v, p): return "(" + "".join(sorted(enc(w, v) for w in adj[v] if w != p)) + ")"
    return min(enc(c, -1) for c in lv) if len(lv) == 1 else min(enc(lv[0], lv[1]) + enc(lv[1], lv[0]), enc(lv[1], lv[0]) + enc(lv[0], lv[1]))
def free(E, n): return any(defect(E, v) == 0 for v in leaves(E, n))
def main():
  for n in range(5, int(sys.argv[1]) + 1):
      m = n - 1; byshape = defaultdict(list)
      for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
          E = tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
          if tree(E, n): byshape[canon(E, n)].append(E)
      ncomp = sealed = conn = 0; dist = Counter(); sealedtrees = 0; nofree = 0; sealedpl = 0
      for sh, P in byshape.items():
          S = set(P); comp = {}; c = 0
          fr0 = [E for E in P if free(E, n)]; nofree += not fr0
          d = {E: 0 for E in fr0}; q = list(fr0)
          def nb(E):
              for dd in range(1, m + 1):
                  for a in range(n - dd):
                      if a != E[dd - 1][0]:
                          F = E[:dd - 1] + ((a, a + dd),) + E[dd:]
                          if F in S: yield F
          for E in q:
              for F in nb(E):
                  if F not in d: d[F] = d[E] + 1; q.append(F)
          for E in P:
              if E in comp: continue
              c += 1; comp[E] = c; st = [E]; hasfree = E in d
              while st:
                  X = st.pop()
                  for F in nb(X):
                      if F not in comp: comp[F] = c; st.append(F)
              ncomp += 1
          cs = defaultdict(list)
          for E in P: cs[comp[E]].append(E)
          s = sum(1 for k, v in cs.items() if not any(E in d for E in v)); sealed += s; sealedtrees += s > 0
          sealedpl += sum(len(v) for k, v in cs.items() if not any(E in d for E in v))
          conn += c == 1
          for E in P:
              if E in d and d[E] > 0: dist[d[E]] += 1
      tot = sum(len(P) for P in byshape.values())
      print(f"n={n}: trees {len(byshape)}; placements {tot}; trees whose G_T is connected {conn}; components {ncomp}; sealed components {sealed} (in {sealedtrees} trees, {sealedpl} placements); trees with no free placement at all {nofree}; same-tree jumps to become free -> count {dict(sorted(dist.items()))}", flush=True)

if __name__ == "__main__": main()
