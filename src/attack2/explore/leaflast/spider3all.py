# Every 3-leg spider with at most 30 vertices, centre at 0: three-step certificate with legs inserted in increasing order
# of length (zigzag on the shortest leg, then the middle leg whole, then the longest whole).  If that order fails or times
# out, the other five orders are tried.  Skips spiders whose centre cannot carry 0 only by reporting 'none'.
import sys,time
from itertools import permutations
src=open('spider3g.py').read().split('for legs in [')[0]
sys.argv=[sys.argv[0],'20']; exec(src)
tot=0; inc=0; other=0; none=[]
for n in range(4,31):
    for a in range(1,n):
        for b in range(1,a+1):
            c=n-1-a-b
            if c<1 or c>b: continue
            legs=(a,b,c); tot+=1
            r,f=solve(legs,(0,1,2))        # last=a (longest), mid=b, first=c (shortest)
            if r=='yes': inc+=1; res='increasing order'
            else:
                res=None
                for o in permutations(range(3)):
                    if o==(0,1,2): continue
                    r2,f=solve(legs,o)
                    if r2=='yes': res='other order %s<-%s<-%s (increasing: %s)'%(legs[o[2]],legs[o[1]],legs[o[0]],r); other+=1; break
                if not res: res='NONE (increasing: %s)'%r; none.append(legs)
            print('S%s n=%d: %s'%(legs,n,res),flush=True)
print('TOTAL %d spiders: increasing order %d, another order %d, none %d %s'%(tot,inc,other,len(none),none))
