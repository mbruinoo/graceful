"""Which rule of cpsum.solve covers each (h,s), h <= H:  I identity, R R7, S slide.  No gaps."""
import sys
from slide import params
H = int(sys.argv[1])
print("rows h, columns s = 0..h+1;  I = identity (s >= h), R = R7, S = slide")
for h in range(1, H+1):
    row = ''
    for s in range(0, h+2):
        n, q = 2*h+1-s, h+1-s
        if q <= 1: row += 'I'; continue
        Q, e, r, p = params(q)
        row += 'R' if n <= 5*Q-1+4*e else 'S'
    print(f"{h:3d} {row}")
