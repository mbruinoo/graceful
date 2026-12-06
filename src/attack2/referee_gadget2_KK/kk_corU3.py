import random,subprocess
from collections import Counter
random.seed(7)
def Uh(c1,c2):
    m=len(c2); 
    if m<3: return False
    p1=c1[0]; p2=c1[1] if len(c1)>1 else 0; A=sum(j*c2[j-1] for j in range(3,m+1))
    return p1>=2 and (p1-1)+2*(p2-1)>=A+3
cases=[]
while len(cases)<150:
    M=random.randint(2,6); m=random.randint(3,5)
    c1=[random.randint(1,14) if i==0 else random.randint(1,3) for i in range(M)]
    c2=[random.randint(1,3) for _ in range(m)]
    s1=sum((i+1)*c for i,c in enumerate(c1)); s2=sum((j+1)*c for j,c in enumerate(c2))
    # fix sum by adjusting count of 1s in the smaller side
    if s1>s2: c2[0]+=s1-s2
    else: c1[0]+=s2-s1
    if not Uh(c1,c2): continue
    if sum(c1)+sum(c2)>34: continue
    cases.append((c1,c2))
lines=[];meta=[]
for c1,c2 in cases:
    M=len(c1);m=len(c2);p1=c1[0];p2=c1[1]
    A=sum(j*c2[j-1] for j in range(3,m+1))
    b=min(p2-1,(A+3)//2); a=A+3-2*b
    assert 0<=a<=p1-1 and b>=0
    Zpos={1:a,2:b}; Zneg={1:1,2:1,**{j:c2[j-1] for j in range(3,m+1)}}
    Ypos=Counter({i+1:c1[i] for i in range(M)}); Ypos.subtract(Counter(Zpos)); Yneg={1:c2[0]-1,2:c2[1]-1}
    for nm,(pp,nn) in (("Y",(Ypos,Yneg)),("Z",(Zpos,Zneg))):
        v=[]
        for k,c in pp.items(): v+=[k]*c
        for k,c in nn.items(): v+=[-k]*c
        lines.append(" ".join(map(str,v))); meta.append(nm)
res=subprocess.run(["./kk_jm"],input="\n".join(lines)+"\n",capture_output=True,text=True,timeout=900).stdout.split()
print(len(lines),Counter(zip(meta,res)), "max size",max(len(l.split()) for l in lines))
