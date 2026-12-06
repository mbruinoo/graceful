# chain2.py: bottom pairing from a periodic close-decision pattern on B = odds with 5 -> 6:
# after P = {3,4,5} one pair is carried; at each leaf (even cell >= 8) close the newest (D) or the
# carried pair (C).  (1,2) is a domino, Q = 2J-1.
import sys
from chain import solve
from bp import check_bp, match_B

def mkpairs(pat, off=0):
    def f(J):
        prs = [(1, 2)]; open_ = [6]; i = off
        for x in range(7, 2 * J + 1):
            if x == 2 * J - 1: continue                     # Q
            if x % 2 == 1: open_.append(x); continue
            d = pat[i % len(pat)]; i += 1
            if len(open_) == 1: d = "D"
            b = open_.pop(-1 if d == "D" else 0)
            prs.append((b, x))
        assert not open_, open_
        return prs
    return f

if __name__ == "__main__":
    pats = sys.argv[1].split(","); Js = [int(x) for x in sys.argv[2].split(",")]
    for pat in pats:
        for off in range(len(pat)):
            out = []
            for J in Js:
                r, dt = solve(J, float(sys.argv[3]), pairs_fn=mkpairs(pat, off))
                out.append(f"{J}:{r if isinstance(r, str) else 'SAT'}")
            print(pat, off, " ".join(out), flush=True)
