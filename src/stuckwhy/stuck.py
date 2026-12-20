import sys
from lines import *
for m in range(3, int(sys.argv[1])+1):
    L = lines(m); st = []; dbl = 0
    for br in L:
        if not single_peels(br, m):
            st.append(br)
            if double_peels(br, m): dbl += 1
    print(m, len(L), "stuck", len(st), "of which double-peelable", dbl)
    if m <= 7:
        for br in st: print("   ", [(a,b) for a,b in br])
