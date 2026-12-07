# Version 2: one 30-point object in the "position list" datatype + a black-box checker.
import random, base64, zlib
random.seed(2026)
n = 30
def rand_valid():
    while True:
        used = {0, n - 1}; a = {n - 1: 0}; ok = True
        for d in range(n - 2, 0, -1):
            opts = [x for x in range(n - d) if (x in used) != (x + d in used)]
            if not opts: ok = False; break
            x = random.choice(opts); a[d] = x; used |= {x, x + d}
        if ok: return [a[d] for d in range(1, n)]
obj = rand_valid()
checker = '''def valid(v):
    v=list(v);m=len(v);n=m+1
    if m<1 or any((not isinstance(x,int)) or x<0 or x>=m-i for i,x in enumerate(v)): return False
    p=list(range(n))
    def f(x):
        while p[x]!=x: p[x]=p[p[x]];x=p[x]
        return x
    for i,x in enumerate(v):
        a,b=f(x),f(x+i+1)
        if a==b: return False
        p[a]=b
    return True
'''
blob = base64.b64encode(zlib.compress(checker.encode(), 9)).decode()
ns = {}; exec(zlib.decompress(base64.b64decode(blob)).decode(), ns); assert ns['valid'](obj)
print("OBJ", obj); print("BLOB", blob); print(len(blob))
