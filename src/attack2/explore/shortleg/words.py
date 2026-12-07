import sys, re
sys.dont_write_bytecode = True
# m=1 k=3: print ownership of labels by leg, from low to high, with role v(valley) t(tip) p(peak) x(x1)
m = int(sys.argv[1])
for line in sys.stdin:
    legs = [tuple(map(int, g.split(','))) for g in re.findall(r'\(([\d,]+)\)', line)]
    if not legs: continue
    own = {}
    names = 'ABCDEFGHIJ'
    order = sorted(range(len(legs)), key=lambda i: -len(legs[i]))
    for idx, i in enumerate(order):
        leg = legs[i]
        for j, x in enumerate(leg):
            role = 'x' if j == 0 else ('t' if j == len(leg) - 1 else ('v' if leg[j] < leg[j-1] else 'p'))
            own[x] = names[idx] + role
    N = len(own)
    print(' '.join(own[v] for v in range(m + 1, m + N + 1)), '  ', [len(l) for l in legs])
