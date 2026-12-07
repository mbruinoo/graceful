"""Every k for a fixed EVEN offset m, by the offset-0 caps of src/rules/len2/rule.py.

Class C_m(n): blocks at offset m with k = n - m/2 legs (top label 2n) and split T = n.
  (n = 0 mod 3 is forced: Lemma R, the labels above a split are 3 * #high outers.)
Rule (m even, no search beyond the stored base blocks):
  n = 0 mod 3, n >= 3*N0+3:  n = 3n0 + c, c in {3,6,9} chosen with n0 = 0 mod 3;
      C_m(n) = shift(C_m(n0), n0, n0+c-1)  +  cap_c(n0)              (cap of rule.py, split 3n0+c)
  n = 1 mod 3:  shift(C_m(n-1), n-1, 1) + loop (2n, n)
  n = 2 mod 3:  n = 3n0 + c, c in {2,5,8}, n0 = 0 mod 3:  shift(C_m(n0), n0, n0+c-1) + cap_c(n0)
Below the reach of the rule: stored blocks (found by CP-SAT, checked like everything else).
"""
import sys, os, json
from core import check, is_split, shift
from caps import graph_to_legs
import rule

BASEFILE = os.path.join(os.path.dirname(__file__), 'bases_even.json')
def load():
    try: return json.load(open(BASEFILE))
    except Exception: return {}
B = load()

def capc(c, n0):
    return graph_to_legs(rule.cap(c, n0))

def classC(m, n):
    """block in C_m(n)"""
    b = B[str(m)]; N0 = b['N0']
    if str(n) in b['C']: return [tuple(x) for x in b['C'][str(n)]]
    assert n % 3 == 0 and n >= 3*N0 + 3, (m, n)
    c = {3: 3, 6: 6, 0: 9}[n % 9]; n0 = (n - c)//3
    return shift(classC(m, n0), n0, n0 + c - 1) + capc(c, n0)

def build(m, k):
    b = B[str(m)]; N0 = b['N0']; n = k + m//2
    if str(k) in b['direct']: return [tuple(x) for x in b['direct'][str(k)]]
    if n % 3 == 0: return classC(m, n)
    if n % 3 == 1: return shift(classC(m, n - 1), n - 1, 1) + [(2*n, n)]
    c = {2: 2, 5: 5, 8: 8}[n % 9]; n0 = (n - c)//3
    assert n0 >= N0
    return shift(classC(m, n0), n0, n0 + c - 1) + capc(c, n0)

def needed(m, N0):
    """the k with no rule (need a stored direct block) and the n of C_m needed as stored base"""
    kmin = 2*m + 1; direct = []
    for k in range(kmin, 3*N0 + 12):
        n = k + m//2
        if n % 3 == 0 and n < N0: direct.append(k)
        elif n % 3 == 1 and n - 1 < N0: direct.append(k)
        elif n % 3 == 2 and (n - {2: 2, 5: 5, 8: 8}[n % 9])//3 < N0: direct.append(k)
    base = [n for n in range(N0, 3*N0 + 3) if n % 3 == 0]
    return direct, base

if __name__ == "__main__":
    if sys.argv[1] == "check":
        K = int(sys.argv[2])
        for m in sorted(B, key=int):
            m_ = int(m); bad = []
            for k in range(2*m_ + 1, K + 1):
                L = build(m_, k)
                if not (len(L) == k and check(m_, L)): bad.append(k)
            nb = [n for n in B[m]['C'] if not is_split([tuple(x) for x in B[m]['C'][n]], int(n))]
            print(f"m={m}: k = {2*m_+1}..{K} all valid" if not bad else f"m={m}: FAIL {bad[:10]}",
                  "| stored class blocks with split:", "all" if not nb else nb)
