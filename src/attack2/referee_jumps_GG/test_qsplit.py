# Q(a,b) = P_a u P_b, P_a = [-a,a]\{0}. Claim: for a<b, no split into two halves
# of size a+b each having interval support. Brute force over all sub-multisets.
import itertools, sys
B = int(sys.argv[1])
def interval_support(Y):
    if sum(Y) != 0: return False
    pos = [y for y in Y if y > 0]; neg = [y for y in Y if y < 0]
    if pos and not set(range(1, max(pos) + 1)) <= set(pos): return False
    if neg and not set(range(min(neg), 0)) <= set(neg): return False
    return True
total = 0
for b in range(1, B + 1):
    for a in range(0, b + 1):
        vals = [v for v in range(-b, b + 1) if v != 0]
        mult = {v: (2 if abs(v) <= a else 1) for v in vals}
        found = 0; n = 0
        for choice in itertools.product(*[range(mult[v] + 1) for v in vals]):
            if sum(choice) != a + b: continue
            Y1 = [v for v, m in zip(vals, choice) for _ in range(m)]
            Y2 = [v for v, m in zip(vals, choice) for _ in range(mult[v] - m)]
            n += 1
            if interval_support(Y1) and interval_support(Y2): found += 1
        total += n
        tag = "a<b" if a < b else "a=b"
        print(f"a={a} b={b} ({tag}): splits examined {n}, interval-support splits {found}")
print("total splits", total)
