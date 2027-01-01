# the instances an earlier run gave up on, as new input lines (one length each):  python3 rest.py families.in spare.out
import sys
inp = {l.split()[0]: l.split()[:-2] for l in open(sys.argv[1])}
for l in open(sys.argv[2]):
    w = l.split()
    if w[0] == "OPEN": b = w[3][2:]; print(*inp[w[1]], b, b)
