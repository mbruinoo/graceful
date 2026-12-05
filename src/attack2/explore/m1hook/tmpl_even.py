# Template search, even case J = 4r+2, k = 2r+1, hub set e3 = [k, 3k] \ {2k+2}.
import sys
from template import solve, show
Jf = lambda r: 4*r+2
def H_e3(J, r): k = J//2; return [x for x in range(k, 3*k+1) if x != 2*k+2]
def O_(H):
    def f(J, r): L = list(range(1, 2*J)) + [2*J+1]; Hs = set(H(J, r)); return [c for c in L if c not in Hs]
    return f
E_ = lambda J, r: [J] + list(range(J+2, 2*J+1))
D_ = lambda J, r: list(range(1, J)) + [J+1]
L_ = lambda J, r: list(range(1, J+1))
if __name__ == "__main__":
    mode, secs, B = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); Rs = [int(x) for x in sys.argv[4:]]
    H = H_e3
    if mode == "slot": res = solve("slot", Rs, B, Jf, H, E_, D_, secs)
    else: res = solve("leaf", Rs, B, Jf, H, O_(H), L_, secs)
    print(mode, "B=%d" % B, "r in", Rs); print(show(res), flush=True)
