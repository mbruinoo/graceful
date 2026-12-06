from lib23 import *
for J in range(3, 40):
    st, M0, p, tau = base(J)
    r = check(st)
    ss = seams(st)
    good = [s for s in ss if s[0] == p and s[1] == tau and len(s[2]) == J]
    print(J, M0, r, "seam ok" if good else "NO SEAM", "shifts", sorted(s[1]-(p-tau) for s in st))
