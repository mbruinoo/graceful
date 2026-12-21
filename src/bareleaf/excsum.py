# excsum.py FILE of fam output: trees without a universal line, and trees where some leaf kind is never last
import sys
n = 0; bad = []; last = []
for l in open(sys.argv[1]):
    f = l.split()
    if 'orb' not in f: print(l.strip()); continue
    n += 1; g = lambda k: int(f[len(f) - f[::-1].index(k)]); bad += [(g('n'), f[0], 'lines', g('lines'))] if g('orb') == 0 else []; last += [(g('n'), f[0])] if g('LASTorbits') < g('orbits') - 1 else []
print(sys.argv[1], 'trees', n, 'no universal line', len(bad), 'some leaf never last', len(last)); [print('  ', *b) for b in sorted(bad)]; [print('   LAST fails', *b) for b in sorted(last)]
