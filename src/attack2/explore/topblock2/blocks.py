"""Tile the label interval [m+1, m+2k] by explicit blocks (each block is a set of
legs in graph form):
  R(s,r)       rotation: outer [s+1,s+2r+1], inner [2s+r+2, 2s+3r+2]
  L(x0,y0,p)   ladder: outer [x0+1,x0+p] u [y0+1,y0+p], inner [x0+y0+2,x0+y0+2p] u {y0+p-x0-1}
  B(x0,y0,h)   sum/difference: outer [x0+1,x0+2h+1] u [y0+1,y0+2h+1],
               inner [x0+y0+h+2, x0+y0+3h+2] u [y0-x0-h, y0-x0+h]
Each block's legs are produced by legs_of(); the tiling is checked by check.py."""
import sys
from check import check

def R_legs(s, r):
    legs = []
    for c in range(1, 2*r+2):
        o = s + c
        x = s + (c + r + 1 if c <= r else c - r)
        legs.append((o + x, o))
    return legs

def perm_disp(p):
    """permutation pi of 1..p (p odd, p=2h+1) with pi(i)-i = all of [-h,h]:
    pi(i) = 2i (i<=h), 2i-p (i>h)."""
    h = (p-1)//2
    return {i: (2*i if i <= h else 2*i - p) for i in range(1, p+1)}

def B_legs(x0, y0, h):
    p = 2*h+1; pi = perm_disp(p); legs = []
    # sums: x_i -> y_{j} with i + j covering [h+2, 3h+2]: j = p+1-pi(i)?  i + p+1-pi(i) = p+1-(pi(i)-i) in [h+2, 3h+2]
    for i in range(1, p+1):
        x = x0 + i; y = y0 + p + 1 - pi[i]
        legs.append((x + y, x))
    # differences: y_j -> x_{pi(j)}: y0+j - x0 - pi(j) = (y0-x0) - (pi(j)-j)
    for j in range(1, p+1):
        y = y0 + j; x = x0 + pi[j]
        legs.append((y - x, y))
    return legs

def L_legs(x0, y0, p):
    legs = []
    X = lambda j: x0 + j; Y = lambda j: y0 + j
    for j in range(1, p+1):
        legs.append((X(j) + Y(j), X(j)))          # X_j -> Y_j
    for j in range(1, p):
        legs.append((Y(j) + X(j+1), Y(j)))        # Y_j -> X_{j+1}
    legs.append((Y(p) - X(1), Y(p)))              # Y_p -> X_1 (difference)
    return legs

def labels(legs):
    s = []
    for u, v in legs: s += [u, v]
    return s

def candidates(z, m, top):
    """blocks whose smallest label is z"""
    for r in range(0, top):
        s = z - 1
        if 2*s + 3*r + 2 > top: break
        yield ("R", s, r), R_legs(s, r)
    for p in range(1, top):
        x0 = z - 1
        for y0 in range(x0 + p, top):
            if x0 + y0 + 2*p > top: break
            if y0 + p <= 2*(x0+1): continue
            yield ("L", x0, y0, p), L_legs(x0, y0, p)
    for h in range(0, top):
        x0 = z - 1
        for y0 in range(x0 + 2*h+1, top):
            if x0 + y0 + 3*h + 2 > top: break
            if y0 - x0 - h <= x0 + 2*h + 1: continue
            yield ("B", x0, y0, h), B_legs(x0, y0, h)

def tile(m, k, maxblocks=4, allsol=False):
    top = m + 2*k
    covered = set(); sols = []; cur = []
    def dfs():
        z = m+1
        while z in covered: z += 1
        if z > top:
            sols.append(list(cur)); return not allsol
        if len(cur) >= maxblocks: return False
        for name, legs in candidates(z, m, top):
            L = labels(legs)
            if min(L) != z or max(L) > top or len(set(L)) != len(L) or any(x in covered for x in L):
                continue
            # differences must be >= m+1 automatically (they are outer labels >= z)
            covered.update(L); cur.append((name, legs))
            if dfs(): return True
            covered.difference_update(L); cur.pop()
        return False
    dfs()
    return sols

if __name__ == "__main__":
    m = int(sys.argv[1]); mb = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    for k in range(int(sys.argv[2]), int(sys.argv[3])+1):
        sols = tile(m, k, mb)
        if sols:
            legs = [l for _, ls in sols[0] for l in ls]
            ok = check(m, k, legs)
            print(m, k, [n for n, _ in sols[0]], ok)
        else:
            print(m, k, "none")
        sys.stdout.flush()
