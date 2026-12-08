# schedmap2.py : for spiders given as tags spA_B_C on stdin (roles A,B,C in that order), list the schedules (p, q, l)
# of sched.cpp that give a build: path (p, q), B,C together, A,C together, then l single insertions on C.
# l = C - B - (A - p) - q, restricted to l <= LMAX and q <= QMAX.
import subprocess, sys
LMAX, QMAX = int(sys.argv[1]), int(sys.argv[2])
for line in sys.stdin:
  import itertools
  legs = list(map(int, line.split()[0][2:].split('_')))
  res = []
  for a, b, c in sorted(set(itertools.permutations(legs))):
    tree = subprocess.run(['python3', '../dmove/gen.py', 'spider', f'{a},{b},{c}'], capture_output=True, text=True).stdout
    ok = []
    for p in range(0, a + 1):
        for q in range(0, min(c, QMAX) + 1):
            l = c - b - (a - p) - q
            if l < 0 or l > LMAX: continue
            o = subprocess.run(['./sched', str(l)], input=tree, capture_output=True, text=True, env={'SCHED': f'{p},{q}'}).stdout
            if 'minL=>' not in o: ok.append((p, q, l))
    ok = ok
    if ok: res.append(((a, b, c), ok))
  print(f'S{tuple(legs)}', res, flush=True)
