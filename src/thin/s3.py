# s3.py: out/s3_N.txt, 12 random three-legged spiders on N dots, all legs >= 2, root = centre, N = 40, 50, 60, 80, 100; and out/legs.txt, out/hubs.txt
import random
R=random.Random(1)
for n in (40,50,60,80,100):
    out=set()
    while len(out)<12:
        a,b=sorted(R.sample(range(1,n-1),2));q=sorted((a,b-a,n-1-b))
        if q[0]>=2: out.add(tuple(q))
    open(f'out/s3_{n}.txt','w').write('\n'.join('('+''.join('('*l+')'*l for l in reversed(q))+')' for q in sorted(out))+'\n')
open('out/legs.txt','w').write(''.join('('+''.join('('*l+')'*l for l in range(k+1,1,-1))+')\n' for k in range(3,9)))
open('out/hubs.txt','w').write(''.join('('+''.join('('+'()'*l+')' for l in range(k,0,-1))+')\n' for k in (5,7,9)))
