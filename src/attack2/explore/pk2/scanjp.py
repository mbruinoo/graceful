import sys; from usub import *
for t in map(int, sys.argv[1:]):
    ok = []
    for jp in [0] + list(range(2, 4*t+3)):
        r = solve(t, jp, secs=10)
        if r: ok.append((jp, len(diag(r[1], t))))
    print(t, ok, flush=True)
