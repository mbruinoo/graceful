"""Family S1: slide with period p = Q + r (r = 2Q-1+2e), n = 0 mod p."""
from template import ok
def slide_low(n, q):
    Q, e = q//2, q % 2; r = 2*Q - 1 + 2*e; p = Q + r
    sig = {}
    for i in range(1, n+1):
        k, t = divmod(i-1, p)          # t in [0,p)
        if t < Q: sig[i] = i + 2*r
        else: sig[i] = i - 2*Q
        if k == 0 and Q <= t < r: sig[i] = i
        if k == 0 and t >= r: sig[i] = i - r
    return sig
def s1(n, q):
    Q, e = q//2, q % 2; r = 2*Q - 1 + 2*e; p = Q + r
    if Q < 1 or n % p or n < 2*p: return None
    sig = slide_low(n, q)
    for i in range(n-p+1, n-p+Q+1): sig[i] = i + r
    return sig
if __name__ == "__main__":
    bad = cnt = 0
    for n in range(4, 400):
        for q in range(2, (n+1)//2+1):
            s = s1(n, q)
            if s is None: continue
            cnt += 1
            if not ok(s, n, q): bad += 1; print("FAIL", n, q)
    print(cnt, bad)
