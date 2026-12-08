# r1map.py : schedule R1 = path with the centre at distance c-b from one end and a from the other, then B and C grown
# together (sched.cpp SCHED=a,c-b, no L).  Prints the spiders S(a<=b<=c) (and role orders) where R1 fails.
import subprocess, sys
N0, N1 = int(sys.argv[1]), int(sys.argv[2])
roles = sys.argv[3] if len(sys.argv) > 3 else 'sorted'
def run(A, B, C, p, q, K=0):
    tree = subprocess.run(['python3', '../dmove/gen.py', 'spider', f'{A},{B},{C}'], capture_output=True, text=True).stdout
    return subprocess.run(['./sched', str(K)], input=tree, capture_output=True, text=True, env={'SCHED': f'{p},{q}'}).stdout
for n in range(N0, N1 + 1):
    bad = []; tot = 0
    for a in range(1, n):
        for b in range(a, n):
            c = n - 1 - a - b
            if c < b: continue
            tot += 1
            o = run(a, b, c, a, c - b)
            if 'minL=>' in o: bad.append((a, b, c))
    print(n, 'R1 fails', len(bad), 'of', tot, bad, flush=True)
