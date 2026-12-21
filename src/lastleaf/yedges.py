# yedges.py P Q: edges of Y(P,Q) (centre 0, leg 0-1-2-3, stars 4 (P leaves) and 5 (Q leaves)); the tip x is vertex 3.
import sys
p,q=int(sys.argv[1]),int(sys.argv[2]); E=[(0,1),(1,2),(2,3),(0,4),(0,5)]; v=6
for i in range(p): E.append((4,v)); v+=1
for i in range(q): E.append((5,v)); v+=1
print(' '.join(f"{a}-{b}" for a,b in E))
