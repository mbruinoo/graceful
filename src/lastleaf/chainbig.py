# chainbig.py FAMILY N COUNT SEED CAP STARTS LASTMODE: T2+N chain search (./lastsearch) with a PRESCRIBED last leaf x,
# trees as in bigcases.py (random: x = leaf farthest from the centre; spider: x = tip of the longest leg; Y: leg tip).
import sys, subprocess, os
sys.argv = sys.argv  # FAMILY N COUNT SEED CAP STARTS LAST
fam, N, CNT, SEED, CAP, STARTS, LAST = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6], sys.argv[7]
here = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], fam, str(N), str(CNT), str(SEED), "1", "1"]
import importlib.util
spec = importlib.util.spec_from_file_location("bc", os.path.join(here, "bigcases_lib.py")); bc = importlib.util.module_from_spec(spec); spec.loader.exec_module(bc)
found = capped = 0
for i in range(CNT):
    E = bc.make(fam, N, SEED, i)  # x is vertex N-1
    line = " ".join(f"{a}-{b}" for a, b in E)
    env = dict(os.environ, X=str(N - 1), LAST=LAST)
    o = subprocess.run([os.path.join(here, "lastsearch"), "-", CAP, STARTS], input=line + "\n", capture_output=True, text=True, env=env).stdout
    print(fam, N, i, o.strip()); f = " found 1 " in o; found += f; capped += (" capped 1" in o)
print("SUMMARY chain", fam, N, "last", LAST, "found", found, "of", CNT, "capped", capped, "cap", CAP, "starts", STARTS)
