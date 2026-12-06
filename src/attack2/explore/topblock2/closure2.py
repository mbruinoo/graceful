"""Which (m,k) follow from the explicit blocks of construct.py and the proved
composition rules?  Records, for each (m,k), the splits of some block.
Rules: base families; hole insertion at a split T (needs j in K(T)); ladder cap at a
split T; [optional] fattening by odd K (Theorem 13A, needs the length-2 rule)."""
import sys
def closure(KMAX, MMAX, fat=False):
    S = {}  # (m,k) -> set of splits
    def add(m, k, splits):
        if k > KMAX: return
        S.setdefault((m, k), set()).update(splits)
    # process by increasing k; m up to what is needed by insertions (T up to m+2k)
    for k in range(1, KMAX+1):
        for m in range(0 if fat else 1, (k-1)//2 + 1):
            top = m + 2*k
            if m == 0 and fat: add(0, k, {top}); continue
            if k == 2*m+1: add(m, k, {top})
            if k == 2*m+2: add(m, k, {2*m+1, top})
            if k == 3*m+2 and m % 2: add(m, k, {top})
            if k == 4*m+1: add(m, k, {top})
            if k == 4*m+2: add(m, k, {3*m+1, top})
            if fat:
                for K in range(3, k+1, 2):
                    h = (K-1)//2
                    if k % K == 0 and (m-h) % K == 0 and m >= h and ((m-h)//K, k//K) in S:
                        add(m, k, {top})
            # insertions into smaller blocks (m, k') with k' < k
            for kp in range(2*m+1, k):
                spl = S.get((m, kp))
                if not spl: continue
                j = k - kp
                for T in spl:
                    if j >= 2*T+1 and (T, j) in S:           # hole insertion
                        add(m, k, {T + 2*j, top} | {t for t in spl if t < T} | {t + 2*j for t in spl if t > T})
                    if j == 2*T+2:                            # ladder cap
                        add(m, k, {2*T+1, top})
    return S
if __name__ == "__main__":
    KMAX, MMAX = int(sys.argv[1]), int(sys.argv[2]); fat = len(sys.argv) > 3
    S = closure(KMAX, MMAX, fat)
    for m in range(1, MMAX+1):
        win = range(2*m+1, min(6*m+4, KMAX)+1)
        miss = [k for k in win if (m, k) not in S]
        allmiss = [k for k in range(2*m+1, KMAX+1) if (m, k) not in S]
        print(m, "window missing %d/%d" % (len(miss), len(win)), "all-k missing %d/%d" % (len(allmiss), KMAX-2*m), "first missing", allmiss[:12])
