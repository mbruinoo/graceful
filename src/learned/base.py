"""scores to beat: always the commoner answer, and the dead test alone. python3 base.py datadir"""
import sys
from model import Data
for n in (16, 17, 18, 19):
    d = Data.load(f"{sys.argv[1]}/{'tr' if n == 16 else 'te'}{n}.pt")
    y = d.y > 0.5
    dead = d.G[:, 3] > 0.5
    print(n, len(d), "won share %.3f" % float(y.float().mean()), "dead test %.3f" % float((y == ~dead).float().mean()))
