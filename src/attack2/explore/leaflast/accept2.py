# Every placement reachable leg by leg (increasing order, all inserts kept) for spiders with legs a<=b(<=c), total <= N:
# which next leg lengths 1..TOP does it accept?  Prints, per spider, the lengths refused by at least one placement.
#   python3 accept2.py N TOP
import sys
N,TOP=int(sys.argv[1]),int(sys.argv[2]); sys.argv=['x','3','0']
src=open('stuck.py').read().split("zig=tuple")[0]
def ins_for(Lx):
    g={}; exec(src.replace("L=int(sys.argv[1])","L=%d"%Lx),g); return g['inserts']
I={l:ins_for(l) for l in range(1,max(TOP,N)+1)}
zig=lambda L: tuple((L-i//2) if i%2==0 else (i+1)//2 for i in range(L))
import itertools
shapes=[s for k in (2,3,4) for s in itertools.combinations_with_replacement(range(1,N),k) if sum(s)<=N]
worst=0
for s in shapes:
    lev=[(zig(s[0]),)]
    for L in s[1:]: lev=sorted(set(g for f in lev for g in I[L](f)))
    if not lev: print(s,'no placement'); continue
    top=min(TOP,max(s)+4, 17-sum(s))
    ref=sorted(l for l in range(1,top+1) if any(not I[l](f) for f in lev))
    big=[l for l in ref if l>max(s)]
    print(s,len(lev),'placements; lengths refused by some placement:',ref,'| tested to',top, '  <-- longer leg refused' if big else '')
