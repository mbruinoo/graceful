"""D range/n and even-plan distance as N grows, lane-0 pieces kept at a fixed share; theta=0.005. python3 scale.py"""
import numpy as np, warnings; warnings.filterwarnings('ignore')
from mech import *
for R in (2,3):
    for N in (500,2000,8000):
        rnd=np.random.default_rng(1); w=1/(8*R)
        lanes=[Lane(N,6,R,w,rnd,.005),Lane(3,8,3,w,rnd,.005,True)]
        p=run(lanes,int(sum(L.n for L in lanes)*.1)); D=p['D'][1:]; L=lanes[0]; z=L.z*(L.n/L.z.sum())
        print(f"R={R} N={N} n={p['n']:.0f} change {p['ch']:.0e}: D range/n {(D.max()-D.min())/p['n']:.5f} (R^2/N {R*R/N:.5f}); sum|z-z0|/n {np.abs(z-L.z0).sum()/L.n:.4f}; var B {np.abs(np.diff(p['B'])).sum():.2f}",flush=True)
