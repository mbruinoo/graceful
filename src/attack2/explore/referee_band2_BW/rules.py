def ok(O,E):
    if E==0:
        T=O; return T>=1 and abs(1-(T%2))<=1
    if E%2==1: x=(E+1)//2; lastrun0=True
    else: x=E//2; lastrun0=False
    T=O+x; nC=(T+1)//2; nR=T//2; delta=T%2
    lastC = (T%2==1)
    nlC=nC-(1 if lastC else 0); nlR=nR-(0 if lastC else 1)
    for a in range(0,min(x-1,nlC)+1):
        b=x-1-a
        if b>nlR: continue
        sr=a; sc=b
        if not lastrun0:
            if lastC: sr+=1
            else: sc+=1
        if abs(1-delta+sr-sc)<=1: return True
    return False
bad=[(O,E) for O in range(0,60) for E in range(0,60) if O+E>0 and not ok(O,E)]
print(len(bad), [b for b in bad if b[0]>0][:20], [b for b in bad if b[0]==0][:20])
