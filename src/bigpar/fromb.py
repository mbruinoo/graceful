# fromb.py: bracket strings on stdin (first word of a line) -> "0 -1 a-b ..." lines
import sys
from fwd import parse
for l in sys.stdin:
    P = parse(l.split()[0]); print(0, -1, ' '.join(f'{P[i]}-{i}' for i in range(1, len(P))))
