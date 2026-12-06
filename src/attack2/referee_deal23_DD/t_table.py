import sys, itertools
sys.path.insert(0,'.')
from rows import *
from math import comb
def t215(J, v):
    vs,n,N=sizes_info(v)
    if J%2==1:
        odd=sum(1 for x in n if x%2==1)
        if odd!=1: return False
        if J%4==3 and J>=7 and vs[-1]<2: return False
        return True
    if J%4==0 or J==6: return all(x%2==0 for x in n)
    return False
rows=[(3,8),(4,7),(5,6),(6,5),(7,5),(8,4),(9,4),(10,6),(11,4),(12,3),(13,3),(14,4),(15,3)]
claim={3:(120,64,0),4:(210,28,0),5:(252,126,0),6:(210,35,0),7:(330,80,25),8:(165,35,0),9:(220,140,0),10:(3003,0,101),11:(364,63,80),12:(91,28,0),13:(105,84,0),14:(680,0,31),15:(136,16,63)}
for J,hi in rows:
    tot=a=b=0
    for v in itertools.combinations_with_replacement(range(hi,0,-1),J):
        v=list(v); tot+=1
        r215=t215(J,v); a+=r215
        new=False
        if J%4==2 and J>=10 and min(v)>=2 and thmF_rows(J,v) is not None: new=True
        if J%4==3 and J>=7 and min(v)==1 and thmG_rows(J,v) is not None: new=True
        if new and not r215: b+=1
    print(J,hi,(tot,a,b),claim[J],'OK' if (tot,a,b)==claim[J] else 'DIFF')
