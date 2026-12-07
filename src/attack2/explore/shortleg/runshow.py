import sys, subprocess, re
sys.dont_write_bytecode = True
# show, for a block, each length with owner leg and its edge (lo,hi) in rank coords (R=lo-m, C=m+N+1-hi)
m = int(sys.argv[1])
for line in sys.stdin:
    legs = [tuple(map(int, g.split(','))) for g in re.findall(r'\(([\d,]+)\)', line)]
    if not legs: continue
    N = sum(map(len, legs)); rows = []
    for i, leg in enumerate(legs):
        for j, (a, b) in enumerate(zip((0,) + leg, leg)):
            L = abs(b - a); lo, hi = min(a, b), max(a, b)
            rows.append((L, 'ABCDEFG'[i], 'x1' if j == 0 else ('tip' if j == len(leg) - 1 else ''), lo - m, m + N + 1 - hi))
    rows.sort(reverse=True)
    print(' '.join(f"{L}{o}{t}(R{R},C{C})" for L, o, t, R, C in rows))
