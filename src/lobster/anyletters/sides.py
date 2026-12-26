# smallest side over all words of class K (letters 0,1,2, no 000) with n nodes, for every n
from collections import defaultdict
best={}
st={('',0):{(0,0)}} 
layers=defaultdict(set); layers[0].add(('',0,0))  # (tail, a, b): a=nodes on side of next spine node, b=other
for n in range(0,45):
    m=None
    for (t,a,b) in layers[n]:
        m=min(a,b) if m is None else min(m,min(a,b))
        for l in (0,1,2):
            u=(t+str(l))[-3:]
            if u=='000': continue
            a2,b2=a+1+(l==2),b+(l>0)
            layers[n+1+l].add((u[-2:],b2,a2))
    if n>=17: print(n,m,end='; ')
