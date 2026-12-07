import sys, re
sys.dont_write_bytecode = True
for line in sys.stdin:
    legs = [tuple(map(int, g.split(','))) for g in re.findall(r'\(([\d,]+)\)', line)]
    if not legs: continue
    for leg in legs:
        L = [abs(b - a) for a, b in zip((0,) + leg, leg)]
        print('  labels', leg, ' lengths', L)
    print()
