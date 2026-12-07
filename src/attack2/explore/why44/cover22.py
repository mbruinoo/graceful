"""Residue classes of L covered by the spiral types of (L,T) found in deal data (typesT),
and the L covered by none.  Usage: python3 cover22.py deals.txt LMIN NMAX"""
import sys, math, re, subprocess
fn, Lmin, NMAX = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
out = subprocess.run([sys.executable, __file__.rsplit('/', 1)[0] + '/typesT.py', fn, str(Lmin)],
                     capture_output=True, text=True).stdout
classes = set()
for line in out.splitlines():
    mt = re.search(r'mod (\d+), L res \[([\d, ]+)\]', line)
    if mt:
        d = int(mt.group(1))
        for r in mt.group(2).split(','):
            classes.add((d, int(r)))
# drop classes implied by others
cl = sorted(classes)
red = set()
for (d, r) in cl:
    for (d2, r2) in cl:
        if (d2, r2) != (d, r) and d % d2 == 0 and r % d2 == r2:
            red.add((d, r))
base = sorted(set(cl) - red)
print("classes (irredundant):", base)
unc = [L for L in range(Lmin, NMAX) if not any(L % d == r for d, r in base)]
print("uncovered L in [%d,%d): %d ; first: %s" % (Lmin, NMAX, len(unc), unc[:40]))
