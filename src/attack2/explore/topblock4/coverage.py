"""Which N = k + (m-1)/2 (m odd) are reached by merges/holes/3-cycles from e=1 base blocks?
Families are given as (c,s) split blocks available at every offset T >= 1, and plain blocks c (2T+c legs)."""
import sys
def cover(split_fams, plain, base_T, LIM):
    states = set((1, T) for T in base_T)   # (e, T)
    frontier = list(states)
    while frontier:
        new = []
        for e, T in frontier:
            for c, s in split_fams:
                st = (2*(c - s) - e, 3*T + s + e)
                if st[1] <= LIM and st not in states and -9 <= st[0] <= 9:
                    states.add(st); new.append(st)
        frontier = new
    N = set()
    for e, T in states:
        n = T + (e - 1)//2; N.add(n)
        for c in plain + [c for c, s in split_fams]: N.add(n + 2*T + c)
        if e == -1: N.add(n + 3)
    return states, N
if __name__ == "__main__":
    LIM = 30000
    fams = [tuple(map(int, x.split(','))) for x in sys.argv[1].split(';')]
    plain = [int(x) for x in sys.argv[2].split(',')] if sys.argv[2] else []
    T0 = int(sys.argv[3])
    base = [T for T in range(T0, 3*T0 + 9) if T % 3 == 2]
    st, N = cover(fams, plain, base, LIM)
    miss = [n for n in range(T0, LIM//3) if n not in N]
    print("missing N (below %d):" % (LIM//3), miss[:40], "... count", len(miss), "largest", max(miss) if miss else None)
