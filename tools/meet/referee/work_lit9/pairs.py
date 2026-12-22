import itertools
def nn(w): return sum(1+int(c) for c in w)
ws=[''.join(p) for L in range(1,11) for p in itertools.product('012',repeat=L) if nn(p)<=10]
for i,a in enumerate(ws):
    for b in ws[i:]:
        if nn(a)+nn(b)+1<=12: print(a,b)
