# Referee TT: driver for tt_tree over the four families and the single solutions.
import sys
from tt_tree import run
B = "../explore/bp5/"
fams = ["famA_J3_Kodd", "famB_J3_Keven", "famC_J2_Kodd", "famD_J2_Keven"]
singles = ["single_K%d" % K for K in range(4, 9)] + ["single_J2_K%d" % K for K in range(3, 10)]
tot = bad = 0; Jseen = {}
for f in fams:
    for iv, Ms in ((list(range(0, 41)), [2, 3, 4, 5]), ([60, 123, 250, 377, 500], [2, 3, 4, 5])):
        for J, M, ok in run(B + f + ".json", iv, Ms):
            tot += 1; bad += (not ok); Jseen.setdefault(f, set()).add(J)
    print(f, "J range", min(Jseen[f]), "..", max(Jseen[f]), "count", len(Jseen[f]), flush=True)
for f in singles:
    for J, M, ok in run(B + f + ".json", [0], [2, 3, 4, 5, 6]):
        tot += 1; bad += (not ok); Jseen.setdefault(f, set()).add(J)
    print(f, "J =", sorted(Jseen[f]), flush=True)
print("trees checked:", tot, "failures:", bad)
