import random,itertools
from omega import *
random.seed(1); bad=0
for trial in range(3000):
    cons=[tuple([random.randint(-12,12)]+[random.randint(-6,6) for _ in range(3)]) for _ in range(random.randint(1,4))]
    box=[]
    for v in (1,2,3):
        e=[6,0,0,0];e[v]=1;box.append(tuple(e));e=[6,0,0,0];e[v]=-1;box.append(tuple(e))
    br=any(all(c[0]+c[1]*x+c[2]*y+c[3]*z>=0 for c in cons) for x,y,z in itertools.product(range(-6,7),repeat=3))
    if sat(cons+box)!=br: bad+=1
print('omega test vs brute force on 3000 systems, mismatches:',bad)
