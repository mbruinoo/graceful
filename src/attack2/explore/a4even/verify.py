# verify.py J_lo J_hi Mmax : build the core for every even J in range, check hypotheses and the trees (M = 2..Mmax)
import sys, time, json
import construct, treecheck
lo, hi, Mmax = map(int, sys.argv[1:4]); Mstep = int(sys.argv[4]) if len(sys.argv) > 4 else 1
bad = []
for J in range(lo, hi + 1, 2):
    t = time.time(); c = construct.core(J)
    if c is None: print(J, 'residual not found'); bad.append(J); continue
    h = treecheck.hyp(J, c)
    tr = [treecheck.tree(J, c, M) for M in range(2, Mmax + 1, Mstep)]
    ok = h == 'ok' and all(x == 'ok' for x in tr)
    if not ok: bad.append(J)
    print(J, 'hyp', h, 'trees', 'ok' if all(x == 'ok' for x in tr) else tr, round(time.time() - t, 1), flush=True)
print('bad', bad)
