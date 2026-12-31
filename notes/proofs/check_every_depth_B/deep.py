import sys, random, time
import plan as P
part = sys.argv[1]; R = random.Random(7); t0 = time.time(); lim = float(sys.argv[2])
J = {'four': ([(2, 4)]*3, 1500, 1, (60, 90)), 'five': ([(2, 2), (2, 2), (1, 3), (3, 3)], 1500, 1, (60, 90)), 'kinds': ([(3, 6), (3, 6)], 1600, 2, (60, 90))}
if part == 'control':
    for m, k in ((200, 100), (200, 300), (200, 900)):
        par = [None]*m+[i for i in range(m) for _ in range(k)]; lab = [0]*len(par); a = P.build(par, lab, 15)[0]; b = P.build(par, lab, 15, split_last=False)[0]
        print(f"last stretch, {m} equal hubs with {k} leaves each: halved for each parent's end {a}, all children at the other end {b}")
    par, lab = P.tree([(20, 300), (1, 3)], 300, R); a = P.build(par, lab, 25)[0]
    try: P.build(par, lab, 25, half=True); 
    except AssertionError as x: print(f"all shares 1/2: the balance (4) fails, as it should; with the right shares error {a}")
else:
    rg, hubs, kd, Ms = J[part]; i = 0
    while time.time()-t0 < lim:
        par, lab = P.tree(rg, hubs, R, kd); M = R.choice(Ms); i += 1
        try: e, q = P.build(par, lab, M, seed=i)
        except ValueError as x: P.ST[str(x)] += 1; continue
        P.ST['trees'] += 1; print(f"{part:6s} children {str(rg):32s} n {q['n']:7d} layers {q['layers']} families {q['families']:2d} M {M:3d} error {e:4d} delta {q['delta']:4d} Delta {q['Delta']:4d} bound {q['bound']}", flush=True)
    print(dict(P.ST)); print({k: float(f"{v:.3g}") for k, v in P.MX.items()})
