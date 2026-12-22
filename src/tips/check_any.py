# check_any.py : legs of 2 only, depth t = 0..9: for which K <= 400 does anyblock.block give a block, and is each one right (slots, lengths)?  Lists the K without one.
from anyblock import block
for t in range(10):
    miss=[];bad=0
    for K in range(1,401):
        B=block(K,0,t)
        if not B: miss.append(K); continue
        s=sorted(x for l in B for x in l); d=sorted(abs(a-b) for l in B for a,b in zip([0]+list(l),l)); bad+=len(B)!=K or any(len(l)!=2 for l in B) or s!=list(range(t+1,t+2*K+1)) or d!=list(range(1,2*K+1))
    print('t =',t,' wrong',bad,' no block at K =',miss)
