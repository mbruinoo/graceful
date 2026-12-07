# Referee AO: recompute B(m,S) from the stated formula, independently maximise the chain bound over e,
# and check every side condition of the final step for N in [threshold, threshold+400].
def ceil_div(a,b): return -(-a//b)
def formula(m,S):
    es=min(S%m, max(0,S-2*m)); t=(S-m-es)//m+1
    X=2**(t-1)*(S+m+1+es)-S          # Python: 2**(-1) is 0.5 when t=0
    N=3*X+ceil_div(7*(S-m)+4,2)
    return max(N,2*S-m+2)-S, t, X, N
def needN(m,S,e):
    s=S-m; X=m+1+e; t=0
    # smallest t with t*m+e > s  (start n>=m+e, +m per doubling, contradiction with n<=s)
    n=m+e; t=1
    while n<=s: X=2*X+S; n+=m; t+=1
    # need (2N-4s-1)/3 >= 2X+s+1
    lo=ceil_div(6*X+7*s+4,2)
    return lo, t, X
bad=[]
for m in range(1,13):
    for S in range(m,90):
        s=S-m; emax=max(0,s-m)
        res=[needN(m,S,e) for e in range(emax+1)]
        Nst=max(r[0] for r in res); estar=[e for e in range(emax+1) if res[e][0]==Nst]
        Bf,t,X,Nf=formula(m,S)
        if Nf!=Nst: bad.append(('closed form',m,S,Nf,Nst))
        thr=max(Nst,2*S-m+2)
        for N in list(range(thr,thr+300))+[thr+10**k for k in range(3,40)]:
            b=N-S; k0=(N-2*s)//3; T=2*k0+1
            if not(k0>=1 and T<=b and b>=2 and N>=2*S-m+2): bad.append(('side',m,S,N)); break
            for e in range(emax+1):
                if T<2*res[e][2]+s+1: bad.append(('cover',m,S,N,e)); break
print('bad:',bad[:20],len(bad))
print('table j=2m,2m+1,2m+2:')
for m in range(1,7): print(m,[formula(m,2*j)[0] for j in (2*m,2*m+1,2*m+2)])
print('m=1 others',{l:formula(1,sum(l))[0] for l in [(2,2,3),(2,2,4),(2,3,3),(3,3,3)]})
for m in range(3,12): assert formula(m,4*m+2)[0]==104*m+112+ceil_div(21*m+18,2)
print('j=2m+1 closed expression ok for m=3..11')
print('S<m (degenerate):')
for m in range(1,7):
    print(m,[(S,formula(m,S)[0]) for S in range(0,m)])
