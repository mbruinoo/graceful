from bsweep import B
def Ne(m,S,e):
    s=S-m; t=(S-m-e)//m+1; X=2**(t-1)*(S+m+1+e)-S; return 3*X+(-(-(7*s+4)//2)), t, X
bad=0
for m in range(1,13):
    for S in range(m,160):
        s=S-m
        vals=[(Ne(m,S,e)[0],e) for e in range(0,max(0,s-m)+1)]
        mx=max(v for v,_ in vals)
        Bv,(t,e,X,Nst)=B(m,S)
        if Nst!=mx: bad+=1; print("argmax mismatch",m,S,Nst,mx)
        # strictness: argmax unique?  also side conditions for all N>=N_B
        NB=Bv+S
        for N in range(NB,NB+60):
            b=N-S
            k0=(N-2*s)//3; T=2*k0+1
            if not(N>=2*S-m+2 and k0>=1 and T<=b): bad+=1; print("side cond fail",m,S,N)
            # delta_T >= T >= 2X+s+1 at X=X_{t-1} of worst e (all e): check for every e
            for e2 in range(0,max(0,s-m)+1):
                t2=(S-m-e2)//m+1; X2=2**(t2-1)*(S+m+1+e2)-S
                if 3*T < 3*(2*X2+s+1): bad+=1; print("N hypothesis fails",m,S,N,e2); break
print("bad",bad)
# table values
for m in range(1,7):
    print(m,[B(m,2*j)[0] for j in (2*m,2*m+1,2*m+2)])
for m in range(3,9): print(m, B(m,4*m+2)[0], 104*m+112+(-(-(21*m+18)//2)))
