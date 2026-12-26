# keeps one of the four forms (word reversed, places from the top) of each line "w p q"; argv: mid = only pairs that the statement does not reach from either side, corner = only pairs with an end on 0 and the other within 4
import sys
CC=(1,1,2,3);OO=(0,1,1,1);seen=set();mode=sys.argv[1]
for l in sys.stdin:
    w,p,q=l.split()[-3:] if l[0]!='I' else l.split()[1:4]
    p=int(p);q=int(q);S=[0,0]
    for i,c in enumerate(w): S[i&1]+=CC[int(c)];S[1-(i&1)]+=OO[int(c)]
    A=S[0];B=S[(len(w)-1)&1];P=A-1-p;Q=B-1-q
    if mode=='mid' and min(p,q,P,Q)<=4: continue
    if mode=='corner' and not((min(p,q)==0 and max(p,q)<=4) or (min(P,Q)==0 and max(P,Q)<=4)): continue
    r=w[::-1];k=min((min(p,q),max(p,q),w,p,q),(min(p,q),max(p,q),r,q,p),(min(P,Q),max(P,Q),w,P,Q),(min(P,Q),max(P,Q),r,Q,P))
    if k in seen: continue
    seen.add(k);print(k[2],k[3],k[4])
