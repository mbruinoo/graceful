# Coarse scan to n=17: which structural families are 100% buildable. Buildable shapes from ./grow (g<n>_shapes.txt);
# all trees from networkx. Canonical form identical to grow.cpp (centre-rooted AHU strings).
import sys, networkx as nx
from collections import defaultdict
def canon(G):
    adj = {v: list(G[v]) for v in G}
    def enc(v, p): return '(' + ''.join(sorted(enc(w, v) for w in adj[v] if w != p)) + ')'
    c = nx.center(G)
    if len(c) == 1: return enc(c[0], None)
    a, b = enc(c[0], c[1]), enc(c[1], c[0]); return min(a + b, b + a)
def is_cat(H):
    I = [v for v in H if H.degree(v) > 1]
    return all(d <= 2 for _, d in H.subgraph(I).degree())
def feats(G):
    n = G.number_of_nodes(); L = [v for v in G if G.degree(v) == 1]; I = [v for v in G if G.degree(v) > 1]
    core = G.subgraph(I); lf = {v: sum(1 for w in G[v] if G.degree(w) == 1) for v in I}
    f = {}
    f['caterpillar'] = is_cat(G)
    f['lobster'] = is_cat(core)
    f['leaves>=internal'] = len(L) >= len(I)
    f['leaves>=internal-1'] = len(L) >= len(I) - 1
    f['leaves>=internal-2'] = len(L) >= len(I) - 2
    f['leaves>=internal-3'] = len(L) >= len(I) - 3
    f['every internal has leaf nbr'] = all(lf[v] >= 1 for v in I)
    f['all but one internal have leaf nbr'] = sum(1 for v in I if lf[v] == 0) <= 1
    f['all but two internal have leaf nbr'] = sum(1 for v in I if lf[v] == 0) <= 2
    f['every core-leaf has >=2 leaves'] = all(lf[v] >= 2 for v in I if core.degree(v) <= 1)
    f['every internal deg>=3'] = all(G.degree(v) >= 3 for v in I)
    f['no vertex of deg 2'] = all(G.degree(v) != 2 for v in G)
    f['<=1 vertex of deg 2'] = sum(1 for v in G if G.degree(v) == 2) <= 1
    f['<=2 vertices of deg 2'] = sum(1 for v in G if G.degree(v) == 2) <= 2
    f['diam<=5'] = nx.diameter(G) <= 5
    f['leaves>=5'] = len(L) >= 5
    f['leaves>=6'] = len(L) >= 6
    f['leaves>=7'] = len(L) >= 7
    return f
if __name__ == "__main__":
  N0, N1 = int(sys.argv[1]), int(sys.argv[2])
  for n in range(N0, N1 + 1):
      good = set(l.split()[0] for l in open(f'g{n}_shapes.txt'))
      tot = defaultdict(int); bad = defaultdict(int); ex = {}; missing = []
      for G in nx.nonisomorphic_trees(n):
          ok = canon(G) in good
          if not ok: missing.append(G)
          for k, v in feats(G).items():
              if v:
                  tot[k] += 1
                  if not ok:
                      bad[k] += 1
                      if k not in ex or len(ex[k].edges()) > 0 and False: ex.setdefault(k, G)
      print(f'n={n} trees {sum(1 for _ in [0]) and len(good)+len(missing)} unbuildable {len(missing)}')
      for k in tot:
          s = f'   {k:38s} trees {tot[k]:6d}  unbuildable {bad[k]:4d}'
          if bad[k]:
              G = ex[k]; s += f"  e.g. degs {sorted((d for _, d in G.degree()), reverse=True)} diam {nx.diameter(G)}"
          print(s)
      sys.stdout.flush()
      with open(f'missing{n}.txt', 'w') as fo:
          for G in missing: fo.write(' '.join(f'{a}-{b}' for a, b in G.edges()) + '\n')
