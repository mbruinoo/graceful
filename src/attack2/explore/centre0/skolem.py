# Skolem sequences of order J with an orientation: each pair (a_i, a_i + i) partitions 1..2J; hub at the lower end
# ("L", v = a_i + i) or the upper end ("U", v = a_i + 2i); need {v_i} = {J+1..2J}.
import sys
def search(J, maxsol=3, hooked=False):
    N = 2*J + (1 if hooked else 0)
    cell = [0]*(N+2); usedv = set(); sol = {}; out = []
    if hooked: cell[2*J] = -1
    def rec(i):
        if i == 0:
            out.append(dict(sol)); return len(out) >= maxsol
        for a in range(1, N - i + 1):
            b = a + i
            if cell[a] or cell[b]: continue
            for o in "LU":
                v = b if o == "L" else b + i
                if not (J+1 <= v <= 2*J) or v in usedv: continue
                cell[a] = cell[b] = i; usedv.add(v); sol[i] = (a, b, o)
                if rec(i-1): return True
                cell[a] = cell[b] = 0; usedv.discard(v); del sol[i]
        return False
    rec(J); return out
if __name__ == "__main__":
    for J in map(int, sys.argv[1:]):
        r = search(J, 2)
        print(J, len(r))
        for s in r: print("   ", " ".join(f"{i}:({s[i][0]},{s[i][1]}){s[i][2]}" for i in sorted(s)))
