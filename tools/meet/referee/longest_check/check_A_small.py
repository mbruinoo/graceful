"""Statement A on sets of lengths at small sizes (all trees): is the path alone lowest?"""
import sys, subprocess
from trees import trees, adj
exe = sys.argv[1]
for I in ([1, 2], [1, 2, 3], [1, 2, 3, 4], [1, 2, 3, 4, 5], [1, 3], [2, 3], [3, 4], [2, 5]):
    J = max(I); mask = sum(1 << (i - 1) for i in I); out = []
    for n in range(max(2 * J, 7), 12):
        T = trees(n)
        inp = "".join("%d %d %d %s\n" % (n, J, mask, " ".join("%d %d" % e for e in t)) for t in T)
        d = [int(x) for x in subprocess.run([exe], input=inp, capture_output=True, text=True).stdout.split()]
        p = [x for t, x in zip(T, d) if max(map(len, adj(n, t))) == 2][0]
        bad = sum(x <= p for x in d) - 1
        out.append("n=%d:%s" % (n, "path alone lowest" if bad == 0 else "%d trees <= path" % bad))
    print("I", I, "; ".join(out), flush=True)
