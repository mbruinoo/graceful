"""Referee CC: exhaustive search for 'pure alpha' zigzag deals of the spider
with K legs of length L (every odd-level label above every even-level label,
centre 0 counted as even level).  Deals are built by handing out m, m-1, .., 1
(lengths strictly decrease outward).  Usage: python3 alpha_zigzag.py"""
import sys

def count_alpha(K, L, limit=1):
    m = K*L
    lam = K*(L//2)           # even-level labels (centre included) are 0..lam
    used = [False]*(m+1); used[0] = True
    tip = [0]*K; depth = [0]*K
    found = [0]
    def rec(n):
        if found[0] >= limit: return
        if n == 0:
            found[0] += 1; return
        seen_state = set()
        for i in range(K):
            if depth[i] == L: continue
            st = (tip[i], depth[i])
            if st in seen_state: continue      # identical legs: symmetry
            seen_state.add(st)
            lev = depth[i] + 1
            for x in (tip[i] + n, tip[i] - n):
                if not (0 < x <= m) or used[x]: continue
                if lev % 2 == 1 and x <= lam: continue
                if lev % 2 == 0 and x > lam: continue
                used[x] = True; old = tip[i]; tip[i] = x; depth[i] += 1
                rec(n-1)
                used[x] = False; tip[i] = old; depth[i] -= 1
    rec(m)
    return found[0]

if __name__ == "__main__":
    for L in range(2, 8):
        for K in range(1, 7):
            if K*L > 30: continue
            print("L=%d K=%d alpha zigzag deal: %s" % (L, K, "yes" if count_alpha(K, L) else "no"))
            sys.stdout.flush()
