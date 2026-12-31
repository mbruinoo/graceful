"""row.py on rows where piece length = number of pieces (clumps of size about sqrt n), and unit-piece checks."""
from row import *
for N in (60,100,200,300,400):
    for order in ("even","sorted"):
        seq=build(N,N,order,11)
        R=solve(seq,N,0,"row"); law=hublaws(R); I=R['info']; rng=np.random.default_rng(2)
        used=max(abs(sum(m.sum() for _,_,m,_ in law[id(a)])-a['c']) for a in R['hubs'])
        dl=laws_equal(R,law) if N<=200 else (float('nan'),0)
        e=realise(R,law,rng); F=solve(seq,N,0,"solo"); es=realise(F,hublaws(F),rng); eh=realise(R,law,rng,at_hub=True)
        n=R['n']
        print(f"N=L={N:4d} {order:6s} n={n:7d} sqrt n={n**.5:4.0f} | resid {I['resid']:.0e} used {used:.0e} minpq {I['minpq']:.2f} zmax/R {I['zmax']:.2f} ellmin {I['ellmin']:+.3f} |k(nu)| {I['E']:.4f} |k(m)| {I['Em']:.4f} |D| {I['D']:.0f} | law gap {dl[0]:.1e} | error: row {e}, solo {es}, at hub {eh}",flush=True)
