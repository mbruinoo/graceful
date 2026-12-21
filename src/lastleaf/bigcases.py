# bigcases.py FAMILY N COUNT SEED ITERS RESTARTS [JOBS]: direct annealing (../leafpeelsa.cpp) for a graceful line of a
# tree T on N dots from which a PRESCRIBED leaf x peels alone; every line found is re-checked here.
# FAMILY: random (uniform labelled tree, x = a leaf at maximum distance from the centre),
#         spider (3..6 legs, random lengths; x = tip of the longest leg),
#         Y (centre with a 3-edge leg and two stars of p, q leaves, p+q = N-6 split at random; x = leg tip).
# prints per tree: found / none, and a summary line.
import sys, random, subprocess, os
from concurrent.futures import ThreadPoolExecutor
fam, N, CNT, SEED, IT, RS = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
JOBS = int(sys.argv[7]) if len(sys.argv) > 7 else 4
here = os.path.dirname(os.path.abspath(__file__))
import importlib.util
spec = importlib.util.spec_from_file_location('bc', os.path.join(here, 'bigcases_lib.py')); bc = importlib.util.module_from_spec(spec); spec.loader.exec_module(bc)
make = lambda i: bc.make(fam, N, SEED, i)
def check(E, lab, n):
    leaf = n - 1; L = [abs(lab[a] - lab[b]) for a, b in E]
    if sorted(L) != list(range(1, n)): return False
    s = lab[leaf]; sh = lambda t: t - (t > s)
    L2 = [abs(sh(lab[a]) - sh(lab[b])) for a, b in E if leaf not in (a, b)]
    return sorted(L2) == list(range(1, n - 1))
def run(i):
    E = make(i); inp = "%d\n" % N + "".join("%d %d\n" % e for e in E)
    o = subprocess.run([os.path.join(here, "leafpeelsa"), str(IT), str(RS), str(SEED * 1000 + i)], input=inp, capture_output=True, text=True).stdout.split("\n")
    if o[0] == "ok":
        lab = list(map(int, o[1].split())); return i, ("found" if check(E, lab, N) else "BAD")
    return i, "none"
with ThreadPoolExecutor(JOBS) as ex: res = list(ex.map(run, range(CNT)))
for i, r in res: print(fam, N, "tree", i, r)
print("SUMMARY", fam, N, "found", sum(r == "found" for _, r in res), "of", CNT, "bad", sum(r == "BAD" for _, r in res), "iters", IT, "restarts", RS)
