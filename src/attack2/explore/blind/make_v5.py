# Blind 5: build history as the object. A word is a list of letters (p, s), s = +1 or -1.
# Start: one bracket 0-1. Letter (p, s): open a new cell at position p (labels >= p move up), then the new point p
# takes the one free length r, joined to p + s*r.  legal(word): every step possible.  same(w1, w2): both legal, same result.
import base64, zlib, random
src = '''def _run(w):
    E=[(0,1)];n=2
    for t in w:
        try: p,s=t
        except Exception: return None
        if s not in (1,-1) or not isinstance(p,int) or p<0 or p>n: return None
        F=[(a+(a>=p),b+(b>=p)) for a,b in E];L=set(b-a for a,b in F)
        if len(L)<len(F): return None
        r=[d for d in range(1,n+1) if d not in L]
        if len(r)!=1: return None
        x=p+s*r[0]
        if x<0 or x>n: return None
        F.append((min(p,x),max(p,x)));E=F;n+=1
    return frozenset(E)
def legal(w): return _run(w) is not None
def same(a,b):
    x=_run(a);y=_run(b)
    return x is not None and x==y
'''
blob = base64.b64encode(zlib.compress(src.encode(), 9)).decode()
ns = {}; exec(zlib.decompress(base64.b64decode(blob)).decode(), ns); legal, same = ns['legal'], ns['same']
random.seed(5)
def randword(k):
    while True:
        w = []
        for i in range(k):
            opts = [(p, s) for p in range(len(w) + 3) for s in (1, -1) if legal(w + [(p, s)])]
            if not opts: break
            w.append(random.choice(opts))
        if len(w) == k: return w
w = randword(12); print("WORD", w, legal(w)); print("BLOB", blob); print(len(blob))
import itertools
for k in range(1, 5):
    c = 0; res = set()
    for w in itertools.product(*[[(p, s) for p in range(i + 3) for s in (1, -1)] for i in range(k)]):
        r = ns['_run'](list(w))
        if r is not None: c += 1; res.add(r)
    print(k, "legal words", c, "distinct results", len(res))
