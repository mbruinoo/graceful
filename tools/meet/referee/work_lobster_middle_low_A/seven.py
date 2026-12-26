# which L (letters i..i*, at most 7, letters 2..m-1 are 2 on side 0 / 0 on side 1) have b(L)>=8, irregular
from itertools import product
own=lambda l:2 if l==2 else 1
for m in range(1,8):
  for s0 in (0,1):
    for w in product((0,1,2),repeat=m):
      if any(w[i]!=(2 if (s0^(i&1))==0 else 0) for i in range(1,m-1)): continue
      if any(len(set(w[i:i+6]))<=2 and (w[i:i+6]==(1,)*6 or w[i:i+6] in((2,0)*3,(0,2)*3)) for i in range(m-5)): continue
      if any(w[i:i+3]==(0,0,0) for i in range(m-2)): continue
      b=sum((own(l) if s0^(i&1) else int(l>0)) for i,l in enumerate(w)); a=sum(l+1 for l in w)-b
      if b>=8: print(w,'first on side',s0,'a,b',a,b)
