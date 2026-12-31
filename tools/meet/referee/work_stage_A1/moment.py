from build import *
for eps in (.018,.005):
    k,h,mu=setup(eps); t=np.linspace(.45,.65,40001); dt=t[1]-t[0]
    c,p,l=dens(t,eps,h,k,4000); r=p.sum()/c.sum()
    a,b=(r*t*c).sum()*dt,(t*p).sum()*dt
    print(f"eps={eps}: r={r:.6f}; int t*r*c*={a:.8f} int t*p={b:.8f} difference per end {a-b:.3e}; lambda*kappa*h*1.25={lam*k*h*1.25:.3e}")
