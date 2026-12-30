from engine import *           # control: page 15 with X-Y below its bound; page 12 with a kind N over a kind N
MODE.update(extra15=True); w=7600;v=8*w;S=6400*v
for D in (S+5*v,S//2,5*v):
    Y=5*S; N=J(w,E(S),J(v,E(Y+D),E(Y)),marked=True); setm(N,Q(w,20)); print('X-Y=%.3f S'%(D/S),'missed/v',float((N.n-size(pos(N,Q(0))))/v))
MODE.update(extra15=False); W=7600*4; l=400*W; a=J(W,E(l),E(l)); b=J(W,E(l),E(l)); T=J(7600,a,b); setm(T,Q(380)); P=pos(T,Q(0)); print('equal over equal: gaps/W',[round(float((q[0]-p[1])/W),2) for p,q in zip(P,P[1:])])
