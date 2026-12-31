from build import *
for eps in (.05,.02,.005):
    k,h,mu=setup(eps); w=eps/20
    t=np.linspace(.3,1,200001)[::40]
    c,p,l=dens(t,eps,h,k); r=(lam*(1+0))
    ft=np.linspace(.3,1,20001); C,P,L=dens(ft,eps,h,k); r=P.sum()/C.sum()
    print(f"eps={eps} h={h:.6f} h/eps={h/eps:.4f} h<=omega={w}: {h<=w}; r={r:.4f}; support parents [{ft[P>0][0]:.4f},{ft[P>0][-1]:.4f}] inner [{ft[C>0][0]:.4f},{ft[C>0][-1]:.4f}] leaves [{ft[L>0][0]:.4f},{ft[L>0][-1]:.4f}]; lemma I=[{.5-eps:.4f},{(1+k)*(.5+eps+h):.4f}]")
    for x in (.5-eps-h/2,.5-eps+4*w,.5,(1+k)*(.5+eps-h/2),(1+k)*(.5+eps)-4*w):
        c,p,l=dens(x,eps,h,k,200000)
        print(f"    x={x:.5f}  c*={c[0]:.4f}  parents={p[0]:.4f}  r*c*={r*c[0]:.4f}")
