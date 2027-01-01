"""python3 forecast.py : the forecast of notes/path_outside_in.md for a path with short branches: best rate r in N(tree)/N(path) ~ e^(r n).
Scaled: u = length/n in (0,1), p(z) = max(|z|-u, 0), z = distance of a number from the centre (1 = end of the line), sign: + if the node is on the mirror side.
w(u) = 1-u + sum (degree-2) p(z) - sum over the few edges far from mirror position (p(a)+p(b)-2p((a+b)/2)); rate = 1/2 mean log(w/(1-u)), w > 0 needed.
Every node of a short branch may sit anywhere; edges of the long path are in mirror position."""
import numpy as np
from itertools import product
u = (np.arange(400) + .5) / 400; p = lambda z: np.maximum(abs(z) - u, 0)
far = lambda a, b: p(a) + p(b) - 2 * p((a + b) / 2)
def rate(w): return .5 * np.mean(np.log(w / (1 - u))) if w.min() > 0 else -9
G = np.linspace(-1, 1, 41); H = np.linspace(0, 1, 21)
def best(name, f, k):
    r = max(((rate(1 - u + f(b, *z)), b) + z) for b in H for z in product(G, repeat=k)); print(name, [round(float(x), 3) for x in r])
best("path, end edge free         ", lambda y, e: -p(e) - far(y, e), 1)
best("leaf deep inside            ", lambda b, l: p(b) - p(l) - far(b, l), 1)
best("legs 1, 1, rest             ", lambda b, l, m: p(b) - p(l) - p(m) - far(b, l) - far(b, m), 2)
best("legs 1, 2, rest             ", lambda b, l, x, e: p(b) - p(l) - p(e) - far(b, l) - far(b, x) - far(x, e), 3)
