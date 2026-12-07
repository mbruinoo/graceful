import sys; sys.argv=['x','0']
from run5_frame import *
bad=0;tot=0
for m in (3,10,40):
    for s in range(1,m+2):
        _,tau=select_and_solve(m,s)
        for i in range(len(tau)-1):
            tt=list(tau); tt[i],tt[i+1]=tt[i+1],tt[i]
            if is_cp(tt,m,s): continue   # genuinely another CP solution
            try: legs=lower(m,s,tt)
            except AssertionError: continue
            tot+=1
            if valid_block(legs,m): bad+=1
print('frame negative control: swapped non-CP cores pushed through lower frame:',tot,'accepted',bad)
