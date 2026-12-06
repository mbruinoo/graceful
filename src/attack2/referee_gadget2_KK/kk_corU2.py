import subprocess,sys
from collections import Counter
sys.argv=['x','18']
exec(open('kk_corU.py').read().split("c3=[x")[0])
c3=[x for x in allX if min(len(x[0]),len(x[1]))>=3]
def ms(pos,neg):
    v=[]
    for k,c in pos.items(): v+=[k]*c
    for k,c in neg.items(): v+=[-k]*c
    return v
lines=[];meta=[]
for cs,cn in c3:
    for tag,(c1,c2) in (("pos",(cs,cn)),("neg",(cn,cs))):
        if not U(c1,c2): continue
        M=len(c1);m=len(c2); p1=c1[0];p2=c1[1]
        A=sum(j*c2[j-1] for j in range(3,m+1))
        b=min(p2-1,(A+3)//2); a=A+3-2*b
        Zpos=Counter({1:a,2:b}); Zneg=Counter({1:1,2:1,**{j:c2[j-1] for j in range(3,m+1)}})
        Ypos=Counter({i:c1[i-1] for i in range(1,M+1)})-Zpos
        Yneg=Counter({1:c2[0]-1,2:c2[1]-1})
        # hypotheses of Thm 21.12 (positive value set interval, negatives in {1,2}); Z: mirror
        assert set(+Ypos.keys() if False else [k for k,v in Ypos.items() if v>0])==set(range(1,M+1))
        assert set(k for k,v in Zneg.items() if v>0)==set(range(1,m+1)) and set(k for k,v in Zpos.items() if v>0)<= {1,2}
        # sign convention: for tag neg the multiset X is mirrored; test the mirrored sets as multisets with the same sign flip
        sgn=1 if tag=="pos" else -1
        for name,(pp,nn) in (("X",(Counter({i:c1[i-1] for i in range(1,M+1)}),Counter({j:c2[j-1] for j in range(1,m+1)}))),("Y",(Ypos,Yneg)),("Z",(Zpos,Zneg))):
            v=ms(pp,nn); v=[sgn*x for x in v]
            lines.append(" ".join(map(str,v))); meta.append((name,cs,cn,tag))
res=subprocess.run(["./kk_jm"],input="\n".join(lines)+"\n",capture_output=True,text=True,timeout=3000).stdout.split()
print(len(lines),Counter((m[0],r) for m,r in zip(meta,res)))
