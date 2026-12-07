"""Every k for a FIXED offset m, by one recursion T -> 3T + s + e that keeps m fixed.

Objects.  A block at offset m with k legs has top label m+2k.  A split T has 'excess' e = (m+2k) - 2T
(so the labels above T number T+e).  Class E_e(m): blocks at offset m with a split T of excess e.
Lemma R: the labels above a split are 3 x (number of high outer labels), so T = -e (mod 3).

Three gap-independent split families H_c (c = 2, 5, 8), each a block at offset T with 2T+c legs and split
S = 2T+c-1 (excess T+2):
  H_2 = ladder (topblock2 B2), H_5 = cap_5 of src/rules/len2 made contiguous, H_8 = new (families.json).
Merge lemma: B in E_e at split T, H at offset T with split S  ==>  merge(B,H) has split S+(T+e) and excess
  2(j-S)-e, with j = #legs of H.  For H_c this is excess 2-e and split T' = 3T + s + e  (s = c-1 = 1, 4, 7).
So E_e(T) and H_c(T) give E_{2-e}(3T+s+e), and for every T' in the right residue class mod 3 exactly one
s in {1,4,7} makes (T'-s-e)/3 an integer in the right class (residues mod 9).
Classes used:  m odd: e = 1 (closed: 1 -> 1) and the pair e = -1 <-> 3.
               m even: the pairs e = 0 <-> 2 and e = -2 <-> 4.
k is reached from exactly one class: T = k + (m-e)/2 must be = -e mod 3 (e in {1,-1,3} for m odd,
{0,2,-2} for m even).  Small T: stored blocks (CP-SAT), file bases_unified.json.
"""
import sys, os, json
from core import check, is_split, shift
from caps import graph_to_legs
import rule
from famsearch import family as fam_legs

HERE = os.path.dirname(os.path.abspath(__file__))
FAM8 = json.load(open(os.path.join(HERE, 'families.json')))["8,7"]
BASEFILE = os.path.join(HERE, 'bases_unified.json')
try: BASES = json.load(open(BASEFILE))
except Exception: BASES = {}

def H(c, T):
    """block at offset T with 2T+c legs and split 2T+c-1"""
    if c == 2:   # ladder: X=[T+1,2T+1], i*=2T+2, Y=[2T+3,3T+3], sums [3T+4,5T+4]
        X = lambda j: T + j; Y = lambda j: 2*T + 2 + j
        L = [(X(j) + Y(j), X(j)) for j in range(1, T+2)]
        L += [(Y(j) + X(j+1), Y(j)) for j in range(1, T+1)]
        return L + [(2*T + 2, Y(T+1))]
    if c == 5:   # cap_5 of rule.py with its high part moved down next to the low part
        E = rule.cap(5, T); dd = 4
        E = [(u - T if u > 2*T+dd else u, w - T if w > 2*T+dd else w, kd) for (u, w, kd) in E]
        return graph_to_legs(E)
    if c == 8: return fam_legs(FAM8, T)

def merge(B, T, top_B, Hl, S):
    """B: block with split T and top label top_B; Hl: block at offset T with split S."""
    gB = top_B - T
    return shift(B, T, S - T) + shift(Hl, S, gB)

def classes(m): return (1, -1, 3) if m % 2 else (0, 2, -2)
def partner(e): return 2 - e

def cls(m, e, T, need_split=True):
    """block in E_e(m) with split T"""
    key = f"{m}:{e}"
    st = BASES.get(key, {})
    if str(T) in st: return [tuple(x) for x in st[str(T)]]
    ep = partner(e)
    for s in (1, 4, 7):
        if (T - s - ep) % 3 == 0:
            Tp = (T - s - ep)//3
            if Tp % 3 != (-ep) % 3: continue
            Bp = cls(m, ep, Tp)
            return merge(Bp, Tp, 2*Tp + ep, H(s + 1, Tp), 2*Tp + s)
    raise ValueError

def lowest(m, e):
    st = BASES.get(f"{m}:{e}", {})
    return min(map(int, st)) if st else None

def derivable(m, e, T, memo=None):
    if memo is None: memo = {}
    if (e, T) in memo: return memo[(e, T)]
    st = BASES.get(f"{m}:{e}", {})
    if str(T) in st: memo[(e, T)] = True; return True
    ep = partner(e); r = False
    for s in (1, 4, 7):
        if (T - s - ep) % 3 == 0:
            Tp = (T - s - ep)//3
            if Tp % 3 == (-ep) % 3 and Tp > m: r = derivable(m, ep, Tp, memo)
    memo[(e, T)] = r; return r

def build(m, k):
    st = BASES.get(f"{m}:direct", {})
    if str(k) in st: return [tuple(x) for x in st[str(k)]]
    for e in classes(m):
        T = k + (m - e)//2
        if T % 3 == (-e) % 3: return cls(m, e, T)

if __name__ == "__main__":
    import importlib.util
    spec = importlib.util.spec_from_file_location("dc", os.path.join(HERE, '..', 'topblock2', 'deal_check.py'))
    dc = importlib.util.module_from_spec(spec); spec.loader.exec_module(dc)
    if sys.argv[1] == "families":
        n1 = int(sys.argv[2])
        for c in (2, 5, 8):
            bad = [T for T in range(1, n1+1) if not (len(H(c, T)) == 2*T+c and check(T, H(c, T)) and is_split(H(c, T), 2*T+c-1) and dc.replay(T, H(c, T)) is True)]
            print(f"H_{c}: block at offset T, 2T+{c} legs, split 2T+{c-1}: fails for T in", bad, f"(T = 1..{n1})")
    if sys.argv[1] == "check":
        K = int(sys.argv[2]); ms = [int(x) for x in sys.argv[3].split(',')]
        for m in ms:
            bad = []
            for k in range(2*m+1, K+1):
                try: L = build(m, k)
                except (ValueError, RecursionError, KeyError): bad.append(k); continue
                if not (L and len(L) == k and check(m, L) and dc.replay(m, L) is True): bad.append(k); continue
                if str(k) not in BASES.get(f"{m}:direct", {}):
                    e = [e for e in classes(m) if (k + (m-e)//2) % 3 == (-e) % 3][0]
                    if not is_split(L, k + (m-e)//2): bad.append(k)
            print(f"m={m}: k={2*m+1}..{K}:", "all valid (two checkers), class blocks have their split" if not bad else f"FAIL {bad[:20]} ({len(bad)})", flush=True)
