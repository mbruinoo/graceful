"""Leaf excess e = c(x) + d - (m-1): c(x) = brackets passing over the leaf's slot, d its bracket length.
Single peel needs e = 0. Tabulate stuck lines by leaf-excess pattern."""
import sys
from collections import Counter
from lines import *
def leafinfo(br, m):
    deg = degrees(br, m); out = []
    for x in range(m):
        if deg[x] == 1:
            d = [b-a for a,b in br if a == x or b == x][0]
            c = len(cross(br, x))
            out.append((x, d, c, c + d - (m-1)))
    return out
if __name__ == "__main__":
  for m in range(5, int(sys.argv[1])+1):
      pat = Counter(); zero_wrong = 0; nst = 0
      allpk = Counter()
      for br in lines(m):
          info = leafinfo(br, m)
          sp = single_peels(br, m)
          for (x,d,c,e) in info:
              allpk[(e, x in sp)] += 1
          if sp: continue
          nst += 1
          es = tuple(sorted(e for *_, e in info))
          if 0 in es: zero_wrong += 1
          pat[es] += 1
      print(m, "stuck", nst, "with an e=0 leaf (wrong crossing set):", zero_wrong)
      print("   leaf (e, peels) over all lines:", sorted(allpk.items()))
      print("   commonest stuck excess patterns:", pat.most_common(8))
