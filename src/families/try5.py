from check import check_chain
from tail import build
def options(a, b, L):
    edges, start, steps = build(a, b, L - 1)   # L-1 = 0 mod 3 construction
    pL = 2 + L; pL1 = 2 + L - 1 if L > 1 else 2
    edges = edges + [(pL1, pL)]
    # relabel x,y: build used x_j = L+1+j..; pL = L+2 collides with x_1 -> shift
    return edges, start, steps
