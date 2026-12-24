"""The short mode of sweep.cpp against its full mode: from the full list of pairs without a cut (big/sN.txt) keep those that
start or end with an unsettled piece of p to 30 nodes in the way the short mode asks
(on v's side the piece and the rest differ by at most 8); both lists must be the same."""
import sys
n,p,full,part=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
bad=set()
for l in open('out/bad.txt'):
    k=l.split()[0]; i=min(j for j in (k.find('L'),k.find('N')) if j>=0); w,t,s=k[:i],k[i],int(k[i+1:])
    bad.add((w,t,s)); bad.add((w[::-1],t,len(w)-1-s))
def hit(w,t,s):
    c=m=0; R=(s+(t=='L'))%2                       # side of v
    on=[(i%2==R)+(ch=='1' and i%2!=R) for i,ch in enumerate(w)]; tot=sum(on); have=0
    for ch in w:
        have+=on[c]; c+=1; m+=1+(ch=='1')
        if m>30: return False
        if m<p or abs(2*have-tot)>8: continue
        if (s<c and (w[:c],t,s) in bad) or (s>=c and (w[:c],'N',c-1) in bad): return True
    return False
def rd(f):
    r=set()
    for l in open(f):
        k=l.split()[0]; i=max(k.find('L'),k.find('N')); r.add((k[:i],k[i],int(k[i+1:])))
    return r
F={x for x in rd(full) if hit(*x) or hit(x[0][::-1],x[1],len(x[0])-1-x[2])}; Q=rd(part)
print(f"n={n} p={p} full {len(rd(full))} kept {len(F)} short mode {len(Q)} only full {len(F-Q)} only short {len(Q-F)}")
