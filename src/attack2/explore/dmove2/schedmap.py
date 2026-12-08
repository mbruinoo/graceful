# schedmap.py : for every 3-leg spider S(a<=b<=c) on n vertices (range given), roles A=a, B=b, C=c, try every
# schedule (p, q) of sched.cpp with l final single insertions on C, l = c - b - (a - p) - q in {0,1,2,...,LMAX},
# and record which (p, q, l) give a build (sched KMAX = l plus slack 0: the budget counts every L).
import subprocess, sys
N0, N1, LMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
def run(a, b, c, p, q, K):
    tree = subprocess.run(['python3', '../dmove/gen.py', 'spider', f'{a},{b},{c}'], capture_output=True, text=True).stdout
    out = subprocess.run(['./sched', str(K)], input=tree, capture_output=True, text=True, env={'SCHED': f'{p},{q}'}).stdout
    return out
for n in range(N0, N1 + 1):
    for a in range(1, n):
        for b in range(a, n):
            c = n - 1 - a - b
            if c < b: continue
            ok = []
            for p in range(0, a + 1):
                for q in range(0, c + 1):
                    l = c - b - (a - p) - q
                    if l < 0 or l > LMAX: continue
                    o = run(a, b, c, p, q, l)
                    if 'minL=>' not in o: ok.append((p, q, int(o.split('minL=')[1].split()[0])))
            print(f'S({a},{b},{c}) n={n}', ok, flush=True)
