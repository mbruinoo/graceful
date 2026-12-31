"""Exact check of the counting step (DISTINCT.md, section 3, "lengths"): for every length d, offset o and direction,
the blocks a for which position a*B+o + e*d can lie in a block of the window of a. Blocks a whose window leaves 0..m-1
or contains a are left out. Claim: at most K+1 for each direction, so at most 2K+2 = w+1 together."""
def run(B=5):
    tight = 0; cases = 0
    for m in range(4, 46):
        for K in range(0, 7):
            ok = [a for a in range(m) if K <= a <= m-1-K and abs(m-1-2*a) > K]
            for d in range(1, m*B):
                cnt = {1: set(), -1: set()}
                for a in ok:
                    e = 1 if 2*a < m-1 else -1
                    for o in range(B):
                        b = (a*B + o + e*d)//B
                        if abs(b-(m-1-a)) <= K:
                            assert 0 <= b < m and b != a
                            cnt[e].add(a)
                assert len(cnt[1]) <= K+1 and len(cnt[-1]) <= K+1, (m, K, d)
                tight += len(cnt[1]) == K+1; cases += 1
    print("counting step:", cases, "cases (m,K,d), all hold; bound attained in", tight)
run()
