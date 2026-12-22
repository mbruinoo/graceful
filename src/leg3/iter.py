# the step rule again and again: legs of 3 on random nodes, p staying ready by the same gap.  python3 iter.py seed runs
import sys, random
from build import build, randtree, brackets, graceful
from swapcheck import sorted_gaps
rng=random.Random(int(sys.argv[1])); tot=miss=bad=0; most=0; exact=0
for _ in range(int(sys.argv[2])):
    ch=randtree(rng,rng.randint(1,6)); pos=build(ch); top=max(pos.values())
    g=top+rng.randint(5,120); p=len(ch); ch[p]=[]; ch[0].append(p); pos[p]=2*g-1; N=2*g-1+rng.randint(0,200); legs=0
    # some more children of v on high and low slots, to hang on
    for _ in range(3):
        s=rng.choice([s for s in range(1,N+1) if s not in pos.values()]); z=len(ch); ch[z]=[]; ch[0].append(z); pos[z]=s
    while True:
        used=set(pos.values()); c=len(used)-1
        Q=[q for q,x in pos.items() if 4*c<x<g or (g>2*c and x>=g+4*c)]
        if not Q: break
        q=rng.choice(Q); x=pos[q]; lim=(x-1)//2 if x<g else min(g-1,(x-g)//2)
        A=[a for a in range(1,lim+1) if len({a,x-a,x-2*a})==3 and not {a,x-a,x-2*a}&used]; tot+=1
        if not A: miss+=1; break
        a=rng.choice(A); u=q
        for s in (a,x-a,x-2*a): z=len(ch); ch[z]=[]; ch[u].append(z); pos[z]=s; u=z
        N+=3; legs+=1
        if legs%5==1:
            E=brackets(ch,pos,N); G=sorted_gaps(E); exact+=1; bad+= not graceful(E,N) or G.get(g)!=g-1
    E=brackets(ch,pos,N); G=sorted_gaps(E); exact+=1; bad+= not graceful(E,N) or G.get(g)!=g-1; most=max(most,legs)
print('steps %d, no swap found %d; lines checked in full %d, wrong %d; most legs on one line %d'%(tot,miss,exact,bad,most))
