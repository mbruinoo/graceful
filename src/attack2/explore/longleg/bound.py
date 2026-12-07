# B(m,S) of the Long-Leg Theorem, computed two ways: closed form, and maximising N(e) over the start offset e.
# Legs: one leg of length b plus legs of total length S (S = 2j for j legs of length 2). s = S - m.
import sys
def chainN(m,S,e):
    s=S-m; t=(S-m-e)//m+1; X=m+1+e
    for _ in range(t-1): X=2*X+S          # X_{i+1} = 2X_i + s + m
    return 3*X+(7*s+4+1)//2               # coverage of X_{t-1}: 2N >= 6X+7s+4 ; also needs N >= 2X (lemma), dominated
def N_closed(m,S):
    t=S//m; rho=S%m; X=2**(t-1)*(S+m+1+rho)-S; return 3*X+(7*(S-m)+5)//2
def B(m,S):
    s=S-m; emax=max(0,s-m)
    N=max(chainN(m,S,e) for e in range(emax+1))
    assert N==N_closed(m,S),(m,S)
    N=max(N,2*S-m+2)                     # x2<x1 needs N > 2S-m+1
    return N-S
if __name__=='__main__':
    print('j=2m, 2m+1, 2m+2 (legs of length 2): B(m,2j)')
    for m in range(1,9):
        print(m,[B(m,2*j) for j in (2*m,2*m+1,2*m+2,2*m+3)])
    print('other short legs, m=1:',{l:B(1,sum(l)) for l in [(2,2,3),(2,2,4),(3,3,3),(2,4,4),(4,4,4)]})
