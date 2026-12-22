# check_swap.py : random sets of pair swaps in the bare nest, s to 1999: slots and lengths stay exactly right.
import random
bad=n=0
for s in range(15,2000,2):
  for t in (0,1):
    M=s-2*t-1; P={}
    for i in range(t+1,s//2+1): x=i if i%2==0 else s-i; P[s-2*i]=(x,s-x)
    D=[d for d in range(t+1+(t%2==1),s//5+1) if d%4==s%4 and 5*d<s and d>=t+1]
    D=random.sample(D,random.randint(0,len(D))); legs=dict(P)
    out=[]
    for d in D:
        for k in (s-2*d,d,3*d): del legs[k]
        out+=[(s-d,d,(s+d)//2),((s+3*d)//2,(s-3*d)//2,(s-d)//2)]
    L=list(legs.values())+out; sl=sorted(v for l in L for v in l); le=sorted(v for l in L for v in [l[0]]+[abs(a-b) for a,b in zip(l,l[1:])])
    n+=1; bad+= sl!=list(range(t+1,t+M+1)) or le!=list(range(1,M+1))
print('blocks',n,'wrong',bad)
