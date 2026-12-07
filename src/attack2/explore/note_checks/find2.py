import sys
sys.argv=['x','0','x']
exec(open('find.py').read().split('n=int')[0])
from collections import Counter
n=int(sys.argv2) if False else 9
out=0
for E in allp(9):
    deg=Counter(); 
    for a,b in E: deg[a]+=1; deg[b]+=1
    if max(deg.values())>3: continue
    R=rem(E)
    if len(R)<2: continue
    P=paths(E); core=P[0][-1][0]
    if not (5<=len(core)+1<=7): continue
    # distinct intermediate placements after first step
    firsts={remove(E,v) for v in R}
    print(E,'R',R,'core',core,len(core)+1,'nseq',len(P)); out+=1
    if out>25: break
