#!/usr/bin/env python3
"""The formula of notes/zero_many_piles.md, section 1, for D(a,b) with one leaf more at its middle: a < 40, 2 <= b < 40, a+b >= 4."""
bad=0;c=0
for a in range(0,40):
  for b in range(2,40):
    if a+b<4: continue
    N=a+b+3; y=1 if N%2 else 2; P=N-y
    num={0:0,1:N,2:y,3:N-y}; L=[N,y,N-y]; A=a;B=b;free=set(range(N+1))-set(num.values())
    ok=len(set(num.values()))==4
    for x in list(range(1,y))+[2*y]:
      if x not in free: ok=False;break
      free.discard(x);L.append(N-x);B-=1
    mid=(N+y)//2
    if ok and mid in free:
      free.discard(mid)
      if A%2: A-=1
      else: B-=1
      L.append(N-mid)
    while ok and free:
      x=min(free);u=N+y-x
      if u not in free: ok=False;break
      free-={x,u}
      if A>=2:A-=2;L+=[abs(x-y),abs(u-y)]
      else:B-=2;L+=[N-x,N-u]
    ok=ok and A==B==0 and sorted(L)==list(range(1,N+1)); c+=1
    if not ok: bad+=1; print(a,b,N)
print("D(a,b) with a leaf at its middle:", c, "pairs a, b; failures:", bad); assert bad == 0
