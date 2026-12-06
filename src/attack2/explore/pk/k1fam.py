import pk, k1tmpl
def ij(k):
    if k % 16 == 1: T, E, hook = k-5, k, [(k-2, k-1)]
    elif k % 16 == 9: T, E, hook = k-4, k-2, [(k, k-3)]
    else: raise ValueError
    return k1tmpl.template(k, T, E) + hook
def pairs(k):
    L = [(k+i, k-i) for i in range(1, k) if i != (k+5)//2] + [(2*k+1, (k-5)//2)]
    U = [(3*k+1-i, 3*k+1+j) for i, j in ij(k)]
    return sorted(L + U)
if __name__ == "__main__":
    bad = []
    for k in range(17, 4001, 8):
        if pk.check(k, pairs(k)) != 'ok': bad.append(k)
    print('bad', bad[:20], 'of', len(range(17, 4001, 8)))
