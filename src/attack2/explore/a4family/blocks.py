# two-group block layering for q=1: group A (alpha stems) and B (beta stems); co-lengths L_k of group G lie in
# block G_k; the 8 blocks are consecutive intervals in the order given by a word over {A,B}.
import sys, itertools
from model import solve
def word_blocks(word, J, alpha):
    beta = J - alpha; pos = 0; blocks = {'A': [], 'B': []}
    for ch in word:
        size = alpha if ch == 'A' else beta
        blocks[ch].append((pos, pos + size - 1)); pos += size
    return blocks
def ext(word, alpha):
    def ex(md, V, J):
        bl = word_blocks(word, J, alpha)
        for i, v in enumerate(V):
            g = 'A' if i < alpha else 'B'
            for k in range(4):
                lo, hi = bl[g][k]; md.Add(v["co"][k] >= lo); md.Add(v["co"][k] <= hi)
        for a, b in zip(V[:alpha], V[1:alpha]): md.Add(a["u1"] < b["u1"])
        for a, b in zip(V[alpha:], V[alpha+1:]): md.Add(a["u1"] < b["u1"])
    return ex
if __name__ == "__main__":
    J, alpha, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    words = sorted(set(''.join(p) for p in itertools.permutations('AAAABBBB')))
    if alpha == J - alpha: words = [w for w in words if w[0] == 'A']
    for w in words:
        r = solve(J, ext(w, alpha), secs=secs)
        st = r if isinstance(r, str) else 'FOUND'
        if st != 'infeasible': print(w, st, flush=True)
    print('done')
