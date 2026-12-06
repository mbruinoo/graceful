"""For each (m,k) list the outer sets O (x-coords, label = m+x) that are a union
of at most two intervals and admit a top block."""
import sys
from solve import solve

def run(m, k, time=5):
    n = 2*k
    found = []
    for a in range(0, k+1):          # O = [1..a] u [b..b+k-a-1]? general: [s, s+a-1] u [b, b+k-a-1]
        pass
    res = []
    for s in range(1, n+1):
        for a in range(1, k+1):
            if s+a-1 > n: break
            rest = k-a
            bs = [None] if rest == 0 else range(s+a+1, n-rest+2)
            for b in bs:
                O = set(range(s, s+a)) | (set() if rest == 0 else set(range(b, b+rest)))
                if max(O) + m > n - 1 + 0 and False: pass
                # quick filters: O+m must be differences <= n-1
                if max(O) + m > n-1: continue
                # parity: sum O + k m == k(2k+1) mod 2
                if (sum(O) + k*m - k*(2*k+1)) % 2: continue
                def ex(M, e, outer, O=O):
                    for x in outer: M.Add(outer[x] == (1 if x in O else 0))
                r = solve(m, k, extra=ex, time=time)
                if r and r != "unknown":
                    res.append((sorted(O)[0], a, b, r))
    return res

if __name__ == "__main__":
    m = int(sys.argv[1])
    for k in range(int(sys.argv[2]), int(sys.argv[3])+1):
        res = run(m, k)
        print(m, k, len(res))
        for s, a, b, r in res[:40]:
            print("   O=[%d,%d]%s" % (s, s+a-1, "" if b is None else " u [%d,%d]" % (b, b+k-a-1)), r)
        sys.stdout.flush()
