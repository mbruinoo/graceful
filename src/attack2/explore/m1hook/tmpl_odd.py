# Template search sanity test, odd case J = 4s+3 (r = s), hub set H1 = {k,k+1} u [k+3,3k+1].
import sys
from template import solve, show
from tmpl_even import O_, E_, D_, L_
Jf = lambda r: 4*r+3
def H1(J, r): k = (J-1)//2; return [k, k+1] + list(range(k+3, 3*k+2))
if __name__ == "__main__":
    mode, secs, B = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); Rs = [int(x) for x in sys.argv[4:]]
    if mode == "slot": res = solve("slot", Rs, B, Jf, H1, E_, D_, secs)
    else: res = solve("leaf", Rs, B, Jf, H1, O_(H1), L_, secs)
    print(mode, "B=%d" % B, "r in", Rs); print(show(res), flush=True)
