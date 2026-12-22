# section 2, claim (i) by brute force on the formula c + l = w for c >= b + 2 (every symmetric set P), b odd: ready at w never; and the count of all lines against famj
import itertools,sys
from gb import brackets,gaps
for b in range(5,int(sys.argv[1])+1,2):
    N=2*b+3;tot=rl=0
    for c in range(b+3,N,2):
        pairs=[(i,c-i) for i in range(1,c//2)]
        for l in range(1,min(c,N-c+1)):
            pr=[p for p in pairs if l not in p]
            for q in itertools.combinations(pr,(b-1)//2):
                B=[c//2]+[x for p in q for x in p]; E=brackets(b,c,c+l,l,B)
                if E is None: continue
                tot+=1; r=set()
                for s,d in gaps(E): r|={s-d,s+d-1}
                rl+=l in r; assert c+l not in r
    print(b,"lines with c high",tot,"+ low",2*b+8,"=",tot+2*b+8,"; ready at l:",rl)
