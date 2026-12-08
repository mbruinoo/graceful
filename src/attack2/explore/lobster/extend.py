"""extend.py -- the other caterpillar seeds containing K: the seed spine may continue past h_1 and/or
h_L into one arm (that arm becomes an end hub whose own leaves may sit in the seed).  Prints the
variants of each input lobster (same tree) for walkany.py."""
import sys, ast
for line in sys.stdin:
    if not line.strip(): continue
    b, a = ast.literal_eval(line)
    out = set()
    def ends(b, a):
        yield b, a
        if a[0]:
            for i in sorted(set(a[0])):
                a2 = [list(x) for x in a]; a2[0].remove(i)
                yield [i] + b, [[]] + a2
    for b1, a1 in ends(b, a):
        for b2, a2 in ends(b1[::-1], a1[::-1]):
            out.add(repr((b2, a2)))
    for o in sorted(out): print(o)
