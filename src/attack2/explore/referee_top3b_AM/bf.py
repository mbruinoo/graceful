import sys, itertools
sys.dont_write_bytecode=True
from ref import check
cnt=0
for p in itertools.permutations(range(1,7)):
    legs=[p[:3],p[3:]]
    if check(legs,0) is None: cnt+=1
print("2 legs offset 0:",cnt)
cnt=0
for p in itertools.permutations(range(1,10)):
    if check([p[:3],p[3:6],p[6:]],0) is None: cnt+=1
print("3 legs offset 0:",cnt)
