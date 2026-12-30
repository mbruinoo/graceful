"""Section 8: the two Gaussian averages (exact), the pointwise bounds (a), (b), the bound on M1, and the tail of Q."""
import sys, numpy as np
from groups import G
rng = np.random.default_rng(3); ok = True; rT = rQ = 0; ta = tb = 0; tm = 9; worstMC = 0; tail = 0
def system(g, d, q, lam):
    k = g.k; I = np.eye(k); V = []; P = []
    for u in range(q):
        z = rng.integers(k, size=d); v = np.array([np.concatenate([I[y], sum(I[g.add[y, w]] for w in z)]) for y in range(k)]); p = np.exp(v@lam); p /= p.sum()
        V.append(v-p@v); P.append(p)
    return np.array(V), np.array(P)                 # q x k x 2k, q x k
def basis(k):
    B = np.linalg.svd(np.eye(k)-1/k)[0][:, :k-1]; Z = np.zeros((k, k-1)); return np.block([[B, Z], [Z, B]])
for t in range(40):
    g = G(*[(2,), (3,), (4,), (2, 2), (5,)][t % 5]); k = g.k; r = 2*k-2; d = 1+t % 2; B = basis(k); q = int(rng.choice([3*k, 40, 90])); lam = B@rng.normal(size=r); lam *= .11*rng.random()/np.linalg.norm(lam)
    V, P = system(g, d, q, lam); X = V@B; Gam = np.einsum('uy,uyi,uyj->ij', P, X, X); e, U = np.linalg.eigh(Gam)
    if e[0] < 1e-9: continue
    Zt = X@(U/np.sqrt(e))@U.T; s = (Zt**2).sum(2); st = s.max(); W = Zt.reshape(-1, r); w = P.reshape(-1)
    K = W@W.T; ET2 = (6*w@K**3@w+9*np.sum((w*(W**2).sum(1)@W)**2))/36; EQ = 3*(P*s**2).sum()
    rT = max(rT, ET2/(st*r/2)); rQ = max(rQ, EQ/(3*st*r))
    x = rng.normal(size=(6000, r)); Y = (x@W.T).reshape(-1, q, k); m = lambda j: np.einsum('suy,uy->su', Y**j, P)
    m2, m3, m4 = m(2), m(3), m(4); T, Q = -m3.sum(1)/6, m4.sum(1); worstMC = max(worstMC, abs((T**2).mean()/ET2-1), abs(Q.mean()/EQ-1)) if q >= 40 else worstMC
    F = Q**.25; EF = F.mean()                        # Gaussian concentration, constant st^(1/4)
    for c in (1, 2, 3): tail = max(tail, (F > EF+c*st**.25).mean()/np.exp(-c*c/2))
    # pointwise, where |X| <= 1: shrink each sample so that its largest |X_u| is 1 or less
    sc = np.minimum(1, rng.random(len(x))**.3/abs(Y).max((1, 2))); m2, m3, m4 = m2*sc[:, None]**2, m3*sc[:, None]**3, m4*sc[:, None]**4
    E = np.einsum('suy,uy->su', np.exp(1j*Y*sc[:, None, None]), P); big = m4 > 1e-9
    ta = max(ta, (abs(np.log(E)+m2/2+1j*m3/6)[big]/m4[big]).max()); tb = max(tb, ((np.log(abs(E))+m2/2)[big]/m4[big]).max())
    T, Q = -m3.sum(1)/6, m4.sum(1); f = np.log(E).sum(1)+m2.sum(1)/2; i = Q <= 1; tm = min(tm, (np.exp(f[i]).real-(1-T[i]**2/2-.4*Q[i])).min())
print('E T^2 / bound: at most %.3f;  E Q / bound: at most %.3f;  sampling agrees within %.1f%%' % (rT, rQ, 100*worstMC)); ok &= rT <= 1 and rQ <= 1+1e-9 and worstMC < .15
print('(a) largest error/m4 %.3f (allowed 1/3); (b) largest excess/m4 %.3f (allowed 1/6)' % (ta, tb)); ok &= ta <= 1/3 and tb <= 1/6+1e-6
print('M1: least of Re(f/g) - (1 - T^2/2 - 0.4 Q): %.1e (need >= 0)' % tm); ok &= tm > -1e-9
print('tail of Q^(1/4): at most %.2f of the bound' % tail); ok &= tail <= 1
# control: without |X| <= 1, bound (b) in the form |f| <= g^(2/3) is false (X = +-6.28 has E e^{iX} = 1)
c = abs(np.cos(2*np.pi)) <= np.exp(-(2*np.pi)**2/3); print('control, |f| <= g^(2/3) far outside M:', c); ok &= not c
sys.exit(not ok)
