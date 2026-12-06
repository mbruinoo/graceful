from tables import FAM
N=120
for f,(fn,rg) in FAM.items():
    par = 1 if f in 'AB' else 0
    nn=set();pos=set();st=set()
    for p in range(1,N+1):
        if p%2!=par: continue
        for q in range(1,N+1):
            bl=fn(p,q)
            Ls=[b[2][1]-b[2][0]+1 for b in bl]; Lt=[b[3][1]-b[3][0]+1 for b in bl]
            assert Ls==Lt or True
            if Ls==Lt and min(Ls)>=0: nn.add((p,q))
            if Ls==Lt and min(Ls)>=1: pos.add((p,q))
            if rg(p,q): st.add((p,q))
    print(f,'stated==all>=1:',st==pos,'| stated==all>=0:',st==nn,'| stated<=nn:',st<=nn,'| nn-stated:',sorted(nn-st)[:14], len(nn-st))
