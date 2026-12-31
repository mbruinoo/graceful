from l15 import *
import sys
for u in (3,9,27,81,243):
    for case in 'OX':
        ok=[];bad=[]
        lim=min(u+3, 40 if u==243 else u+3)
        for d in range(3,lim+1):
            try:
                run(u,d,case,1); ok.append(d)
                if u<=27 or d<=8: 
                    for g in (3,9):
                        if u*g<=729: run(u,d,case,g)
            except AssertionError as e:
                bad.append((d,str(e)[:60]))
            except Exception as e:
                bad.append((d,repr(e)[:60]))
        print(u,case,"ok:",ok,"first failures:",bad[:4],flush=True)
