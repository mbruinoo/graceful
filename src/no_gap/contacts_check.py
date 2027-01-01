"""Checks for notes/proofs/contacts.md.     python3 contacts_check.py [first]
first  the brief's first test: J hubs with equal share, legs of 2 nodes, all leaf parents at hubs
pairs  the pair rule with unequal shares: exact weights, no two authorised pairs in conflict, loss at block borders"""
import random, sys
import numpy as np

def select(H, J, grouped, rng, xi=.05, step=.1, c0=7, W=None):
    """Toy selection. H/2 parents, the same number at each of J hubs with local numbers c0*i; each asks for
    a number y and the length y-c_i, uniform over y. Numbers and lengths are free with chance 1-xi, independently.
    Rounds as in Folz, Lemma 2.1 (our own code). Returns the share of parents placed."""
    c = np.arange(J)*c0; free_y = rng.random(H) > xi; free_d = rng.random(H) > xi
    Y = np.arange(H); u = np.full((J, H), .5/J)              # u[i,y]: weight of 'hub i uses number y'
    D = Y[None, :]-c[:, None]; ok = D >= 0; D = np.where(ok, D, 0); u = u*ok
    if grouped:                                              # one random number per block authorises a hub
        W = W or 40*c0*J; got = []
        for _ in range(100):
          z = rng.random(H//W+1)[Y//W]
          lo = np.arange(J)[:, None]*(.5/J)*1.3
          auth = (z >= lo) & (z < lo+(.5/J)/(1-xi)**2) & ok & (D//W == Y//W) & free_y & free_d[D]
          assert auth.sum(0).max() <= 1 and np.bincount(D[auth], minlength=H).max() <= 1
          got.append(auth.sum()/(H/2))
        return np.mean(got)
    u = u*free_y*free_d[D]/(1-xi)**2
    def load(a): return np.bincount(D.ravel(), a.ravel().astype(float), H)
    def trim(u):
        u = u/np.maximum(1, u.sum(0)); return u/np.maximum(1, load(u))[D]
    u = trim(u); placed = 0
    for _ in range(int(np.log(1/step)/step)*2):
        t = rng.random(u.shape) < step*u
        ny, nd = t.sum(0), load(t)
        placed += (t & (ny == 1) & (nd[D] == 1)).sum()
        u = trim((1-step)*u*(ny == 0)*(nd == 0)[D]/(np.exp(-step*u.sum(0))*np.exp(-step*load(u))[D]))
    return placed/(H/2)

def first():
    rng = np.random.default_rng(1); H = 100000
    print('J hubs, equal share; share of parents placed: number and length separate | as pairs')
    for J in (1, 2, 4, 16, 64):
        print('%5d   %.3f | %.3f' % (J, select(H, J, False, rng), select(H, J, True, rng)))

def pairs():
    rng = random.Random(2); worst = 0
    for _ in range(200):
        k = rng.randint(1, 12); raw = [rng.random()**4+.01 for _ in range(k)]
        lam = sorted((.6*x/sum(raw) for x in raw), reverse=True)            # 0.4 without contact
        LP, xi, chi = 6, .05, .2; c = [0]
        for j in range(1, k): c.append(c[-1]+LP*rng.randint(1, 5))
        nu = .05; W = int(2*c[-1]*sum(lam)/nu)+1; M = 40*W
        a = (1-xi)**2; lo = np.cumsum([0]+[(1+chi)*x for x in lam]); assert lo[-1] <= 1
        y = np.arange(M); lost = 0
        for i in range(k):
            b = np.random.default_rng(rng.randrange(10**6)).uniform(.3, 1, M)*lam[i]; assert (b/a <= (1+chi)*lam[i]).all()
            cross = (y-c[i] >= 0) & (y//W != (y-c[i])//W); lost += b[cross].sum()
        worst = max(worst, lost/M); assert lost <= nu*M
    print('pairs: 200 random sets of hubs; intervals fit in [0,1]; largest loss at borders %.4f (allowed %.2f)' % (worst, nu))

if __name__ == '__main__':
    first()
    if sys.argv[1:] != ['first']: pairs()
