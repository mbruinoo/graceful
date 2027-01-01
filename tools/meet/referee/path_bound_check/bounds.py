import sys, math
def P(n):
    # exact: product over j=0..n-2 of 1+isqrt(j), grouped by value
    r = 1; m = 0
    while m*m <= n-2:
        c = min((m+1)*(m+1)-1, n-2) - m*m + 1
        r *= (1+m)**c; m += 1
    return r
def U(n): return 2*(math.sqrt(math.e)*(1+0.5*math.sqrt(math.pi*n)))**(n-1)
assert all(P(n) == math.prod(1+math.isqrt(j) for j in range(n-1)) for n in range(1,300))
own = dict(tuple(map(int, l.split())) for l in open(sys.argv[1]))
tab = dict(own)
if len(sys.argv) > 2:
    oeis = dict(tuple(map(int, l.split()[:2])) for l in open(sys.argv[2]) if l.strip() and l[0] != '#')
    print("own counts equal A006967 for n in 2..%d:" % max(own), all(own[n] == oeis[n] for n in own if n >= 2 and n in oeis))
    tab.update(oeis)
top = max(tab)
print("G(n) <= 2P(n) for n = 2..%d:" % top, all(tab[n] <= 2*P(n) for n in tab if n >= 2), "| P(7) =", P(7), "G(7) =", tab[7])
print("smallest 2P/G for n>=2:", min(2*P(n)/tab[n] for n in tab if n >= 2))
print("2P <= U for n=2..600:", all(math.log(2*P(n)) <= math.log(2)+(n-1)*math.log(math.sqrt(math.e)*(1+.5*math.sqrt(math.pi*n))) for n in range(2, 601)))
# thresholds of C, exact integers
for n, k in ((100, 60), (1000, 559), (1000000, 526434)):
    p = P(n); f = math.factorial(k); g = f//k
    print(n, k, "exact: k!>P", f > p, "(k-1)!>P", g > p, "ln margins %.2f %.2f" % (math.lgamma(k+1)-sum(math.log(1+math.isqrt(j)) for j in range(n-1)), math.lgamma(k)-sum(math.log(1+math.isqrt(j)) for j in range(n-1))), "share %.4f" % (k/n))
for n, k in ((100, 81), (1000, 697), (1000000, 592878)):
    lu = math.log(2)+(n-1)*math.log(math.sqrt(math.e)*(1+.5*math.sqrt(math.pi*n)))
    print("old U rule", n, k, math.lgamma(k+1) > lu, math.lgamma(k) > lu)
