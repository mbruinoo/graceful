# re-check M=1 search output lines "J [(mid, hub, leaf), ...]" with the independent checker
import sys, ast
from checkall import check
for line in open(sys.argv[1]):
    J, rest = line.split(" ", 1); J = int(J); st = ast.literal_eval(rest.strip())
    if st is None: print(J, "no solution found"); continue
    print(J, check(J, 1, [(y, h, [f]) for y, h, f in st]))
