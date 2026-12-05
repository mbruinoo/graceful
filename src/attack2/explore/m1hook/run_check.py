# Run both explicit families through the independent checker (check.py) and through the allJ checker,
# test the pairing conditions directly, and run a mutation test on check.py.
import sys, random
sys.path.insert(0, "../allJ")
from family import odd_3mod4, even_2mod4, legs
from check import check
from checkall import check as check2
N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000

def pairing_ok(J, e, f):
    L = set(range(1, 2*J)) | {2*J+1}; E = {J} | set(range(J+2, 2*J+1)); D = set(range(1, J)) | {J+1}
    H = set(e)
    return (len(H) == J and H <= L and set(f) == H and sorted(e.values()) == sorted(E)
            and sorted(v - h for h, v in e.items()) == sorted(D)
            and sorted(f.values()) == sorted(L - H) and sorted(abs(v - h) for h, v in f.items()) == list(range(1, J+1)))

bad = []; n = 0
for J in range(7, N+1):
    if J % 4 == 3: fam = odd_3mod4
    elif J % 4 == 2 and J >= 10: fam = even_2mod4
    else: continue
    e, f = fam(J); st = legs(J, e, f); n += 1
    if not pairing_ok(J, e, f) or check(J, st) != "ok" or check2(J, 1, [(y, h, [z]) for y, h, z in st]) != "ok":
        bad.append(J)
print(f"families checked for {n} values of J in [7,{N}] (J = 3 mod 4, and J = 2 mod 4 with J >= 10); failures: {bad}")

# mutation test: swap two labels at random; the checker must reject every mutant
random.seed(1); rej = tot = 0
for _ in range(3000):
    J = random.choice([j for j in range(7, 200) if j % 4 == 3 or (j % 4 == 2 and j >= 10)])
    fam = odd_3mod4 if J % 4 == 3 else even_2mod4
    st = [list(x) for x in legs(J, *fam(J))]
    a, b = random.sample(range(J), 2); i, j = random.randrange(3), random.randrange(3)
    if st[a][i] == st[b][j]: continue
    st[a][i], st[b][j] = st[b][j], st[a][i]; tot += 1
    rej += check(J, [tuple(x) for x in st]) != "ok"
print(f"mutation test: {rej} of {tot} random label swaps rejected")
