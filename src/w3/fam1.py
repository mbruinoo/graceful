# fam1.py K0 K1 STEP SHAPE...: codes of one-hub shapes, A = k leaves
import sys
for sh in sys.argv[4:]:
    for k in range(*map(int,sys.argv[1:4])): print(sh.replace('A','()'*k))
