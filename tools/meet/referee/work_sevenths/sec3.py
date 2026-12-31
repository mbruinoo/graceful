from lib import *
def build(k,s):
    n,E=endtree(k,0,0,s,0)   # copies first, then paths
    x={0:0};y={};v=1;K=s+k;a=s+3*k+1
    for j in range(1,k+1):
        c=v;v+=1;y[c]=s+j-1
        for h in (1,2,3):
            m=3*(j-1)+h-1; vv=v;w=v+1;v+=2
            x[vv]=s+m+1; y[w]=K+(m if k%2 else (m+1)%(3*k))
    for i in range(1,s+1):
        p=v;e=v+1;v+=2;y[p]=i-1;x[e]=i
    f=[a-1-x[u] if u in x else a+y[u] for u in range(n)]
    return n,E,f
worst={}
for k in range(1,61):
  for s in range(0,121):
    n,E,f=build(k,s); d=size(n,E,f)
    low = 23*k/4+3*s/2-1 if k<=s else 11*k/2+7*s/4-1
    assert d>=low,(k,s,d,low)
    assert f[0]==a if False else f[0]==s+3*k
    if s==0: assert d==((11*k+1)//2 if k%2 else 11*k//2-(k%4==0)),(k,d)
    if k>=10: assert d-(21*k/4+3*s/2)>=1.5,(k,s,d)
print("sec3 ok")
print("s=0 short of 3/4:",[k for k in range(1,400) if (lambda b:size(*b))(build(k,0))<c34(7*k+1)])
# control: identity permutation for even k should lose
import random
# inequalities
for q in range(0,200):
  for r in range(0,200):
    N=q+r; assert alpha(q,r)-9*N/4>=max(-3/4,N/12-1)-1e-9,(q,r)
for s in range(0,500): assert T(s)-1.5*s>=s/6-1/3-1e-9 and T(s)>=1.5*s
print("ineq ok")
