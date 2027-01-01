"""Counts exponentials through the four lists of notes/proofs/middle_case.md.
level k means: at most exp applied k times to a power of 1/eta (for small constants, of their inverse).
Products, sums, fixed powers: maximum of the levels.  a^b with b not fixed: max(level b + 1, level a)."""
def P(a,b): return max(b+1,a)
def run(name,beta=0,d=None,thstar=0):
    c={}
    tau=beta; thR=tau; p1=thR; rho=thR
    delta=max(rho, P(p1,d) if d is not None else 0)
    L=Lam=delta
    g0=max(L,delta,beta)
    g=P(g0,P(0,0))              # g0^(3^(128/eta))
    Kp=Lam; D2=P(g,Kp); ell=max(Kp,D2); s1=P(g,ell); K1=s1; V=max(ell,g)
    cg=P(p1,g)
    alpha=max(delta,s1,cg,g,V,K1,beta,thstar)
    omega=max(delta,alpha,ell,L)
    theta=max(omega,P(g,ell),L)
    K0=Dst=theta; K=K0; nu=max(omega,K0); e=max(omega,K0,rho)
    s=max(e,K); cQ=max(e,P(s,K)); c1=max(cQ,nu,L,tau); I=max(K0,omega)
    lam=P(max(c1,beta),P(K,I))  # lambda_I: exponent about (K+6)^I
    N=max(lam,P(max(s,lam),K),Dst,theta, g, d or 0)
    for k in 'delta g D2 ell s1 alpha theta K0 cQ lam N'.split(): c[k]=locals()[k]
    print(f"{name:28s}",' '.join(f'{k}:{v}' for k,v in c.items()))
    return c
E1=run('even, many hubs'); E2=run('even, one hub',beta=E1['lam'])
t=max(E1['theta'],E2['theta'])
S1=run('saved node, many hubs',d=t,thstar=t); S2=run('saved node, one hub',beta=S1['lam'],d=t,thstar=t)
N=max(x['N'] for x in(E1,E2,S1,S2)); print('theta*, d:',t,'  N(eta):',N)
assert (E1['N'],E2['N'],S1['N'],S2['N'])==(5,9,12,16)
