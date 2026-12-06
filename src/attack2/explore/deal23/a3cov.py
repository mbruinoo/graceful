# Exact deal reach (Lemma 22.17) for stems of length 3 with every stored core of that J.
import json, os, sys
from a3 import shifts
from reach import reach, multisets
R = os.path.join(os.path.dirname(__file__), '..', '..')
FILES = ['explore/stems3/certs_A3.jsonl', 'explore/stems3/certs_A3q1.jsonl', 'referee_stems_M/certs_A3q1_mixed.jsonl']
def allcores(J):
    out = []
    for f in FILES:
        for line in open(os.path.join(R, f)):
            C = json.loads(line)
            if C["J"] == J: out.append(C)
    return out
if __name__ == "__main__":
    J, H = int(sys.argv[1]), int(sys.argv[2])
    B = [(shifts(C), C["q"]) for C in allcores(J)]
    n = r = 0; miss = []
    for sz in multisets(J, 1, H):
        n += 1
        if any(reach(S, q, sz) for S, q in B): r += 1
        else: miss.append(sz)
    print(f"A=3 J={J} ({len(B)} cores) sizes 1..{H}: {n} vectors, deal reach {r}; first misses {miss[:6]}")
