"""UNEVEN.md Lemma 1: throw out hubs of leverage above theta one at a time; count them against 3 d^2 ln(n)/theta + d. Very uneven integer vectors."""
import random
import numpy as np
from fractions import Fraction
worst = 0
for seed in range(60):
    r = random.Random(seed); N = r.choice([60, 150, 300]); K = r.choice([1, 2, 3]); d = 1+2*K; theta = r.choice([.05, .1, .3]); V = []
    for _ in range(N):
        v = [1]
        for k in range(1, K+1):
            f = int(r.paretovariate(.6)) if r.random() < r.choice([.02, .3, .9]) else 0
            f = min(f, 10**4); v += [f, sum(r.randrange(2**(k-1), 2**k) for _ in range(f))]
        V.append(v)
    V = np.array(V, float); n = V.sum()+1; S = list(range(N)); out = 0
    while S:
        W = V[S]; W = W/np.abs(W).max(0).clip(1); Q, s, _ = np.linalg.svd(W, full_matrices=False); h = (Q[:, s > 1e-9*s[0]]**2).sum(1); j = int(h.argmax())
        if h[j] <= theta: break
        S.pop(j); out += 1
    b = 3*d*d*np.log(n)/theta+d; worst = max(worst, out/b); assert out <= b
    if S:                                            # consequence: largest entry <= theta*|S| * average, in every coordinate
        W = V[S]; assert (W.max(0) <= theta*len(S)*W.mean(0)*(1+1e-6)+1e-9).all()
print(f"60 random families: never more thrown out than the lemma allows, at most {worst:.3f} of it; 'largest <= theta N x average' holds in what is left")
