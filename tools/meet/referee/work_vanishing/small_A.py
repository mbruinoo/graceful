#!/usr/bin/env python3
"""Small checks of referee A. python3 small_A.py
 a) second eigenvalue of two steps, ordinary stage: ideal, and thinned at random late in the draw (few numbers left).
 b) the recursion for rho (own discretisation): (b) rho*level, (e) side edges per doubling, (c) jump from stage to stage.
 c) page rule: at how many y is the sum over H1 spoiled by far nodes that sit in R0?"""
import numpy as np, random
from corner_A import build
def gap(n, keepx=1., keepz=1., seed=0):
    r = np.random.default_rng(seed); u = np.linspace(-1, 6, n); du = u[1]-u[0]
    k = np.rint(np.add.outer(u, u)/du).astype(int)+int(3/du); pz = r.random(k.max()+5) < keepz
    a, b = r.random(n) < keepx, r.random(n) < keepx
    v = np.add.outer(u, u); W = ((v >= 0) & (v < 10) & (abs(np.subtract.outer(u, u)) <= 2) & pz[k])[a][:, b].astype(float)
    W = W[W.sum(1) > 0][:, W.sum(0) > 0]
    s = np.linalg.svd(W/np.sqrt(np.outer(W.sum(1), W.sum(0))), compute_uv=False); return round(float(s[1]**2), 3)
print('a) ideal', gap(600), gap(1200), ' numbers kept .1, places .1:', gap(4000, .1, .1), ' .05, .05:', gap(6000, .05, .05))
# b) unit T=1, u from 0; first part: H1 (1.1..1.62), H2 (1.62..2) uniform density h per place; R0=(.04,.05], R=(.56,.61]
dt = .005; N = int(60/dt); u = (np.arange(N)+.5)*dt
def part(z0, z1, a, b):   # density at raw y=1+u, one end
    lo = np.maximum(z0, 1+u+a); hi = np.minimum(z1, 1+u+b); return np.maximum(hi-lo, 0)/(2*(b-a))
rho = part(1.1, 1.62, .04, .05)+part(1.62, 2., .56, .61); M = .9
off = np.arange(dt/2, 1, dt)                    # T-x, x in S
kap = .02; edges = [.02*(1+kap)**j for j in range(int(np.log(3000)/np.log(1+kap)))]
rb = np.zeros(2*N); eaten = 0; per = {}
stage = np.searchsorted(edges, u, side='right')-1; done = -1
for k in range(N):         # rho(y) needs places z=u-(T-x) <= u; stage value needs rho near s/2
    j = stage[k]
    if j >= 0 and j > done:
        s = edges[j]; i0, i1 = int(.49*s/dt), int(.51*s*(1+kap)/dt)+1
        rj = rho[i0:max(i1, i0+1)].mean(); rb[u.searchsorted(s):u.searchsorted(s*(1+kap))+1] = rj; done = j
    lo = k-len(off); seg = rb[max(lo, 0):k]; rho[k] += .5*seg.sum()*dt
for a in range(-1, 5):
    i = (u > 2.**a) & (u <= 2.**(a+1)); print('b) level %.2f-%.2f: rho*level/M %.2f..%.2f, places given to side edges / M %.2f' % (2.**a, 2.**(a+1), (rho*u)[i].min()/M, (rho*u)[i].max()/M, rb[:N][i].sum()*dt/M))
for pick in ('random', 'small'):
    r = build(101, 40, 1500, 'end', 'page', pick, 1, 2); T = r['T']; H = r['H1']
    # recover far nodes in R0: rebuild list from numbers of R0 that are neither... (build returns share only) -> use cloud
    C = r['cloud']; R = (.04*T, .08*T); out = []
    for y in range(int(1.2*T), int(1.2*T)+400):
        xs = [z-y for z in H if R[0] < z-y <= R[1]]; out.append(sum(x in C[1] for x in xs)/len(xs))
    print('c)', pick, 'terms per y', len(xs), 'share of terms lost to far nodes in R0: mean %.4f, least %.4f, most %.4f' % (np.mean(out), min(out), max(out)))
