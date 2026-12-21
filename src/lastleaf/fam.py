# fam.py K: the tree F(K) that is the only tree on K+8 dots (K = 5..8, n = 13..16) with a leaf that is never the
# last T2 insert of a T2+N chain (src/pairrule pairmine, lastT2 flag): hub 1 joined to a star centre 2 with K leaves,
# a star centre with 2 leaves, and a path 1-0-a-b (b is the bad leaf).
import sys
K=int(sys.argv[1]); E=[(0,1),(1,2)]; v=3
for i in range(K): E.append((2,v)); v+=1
s=v; E.append((1,s)); E.append((s,s+1)); E.append((s,s+2)); a=s+3; E.append((0,a)); E.append((a,a+1))
print(' '.join(f"{x}-{y}" for x,y in E))
