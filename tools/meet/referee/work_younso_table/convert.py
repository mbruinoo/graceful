"""python3 -I convert.py subcubic_lobster_rules.json > his.txt : the published table (JSON rows [a, word, b, f], -1 start, -2 finish; same order of nodes
in f as here) in the format of gen.cpp.  Reads data only; checks the SHA-256 printed in the paper and that every field is what it should be."""
import sys,json,hashlib
from collections import Counter
b=open(sys.argv[1],"rb").read(); h=hashlib.sha256(b).hexdigest()
assert h=="f1e26f8a0944ee8de9fd40fdce9310c2360d3ff7d31236737d1a10dc4403e1d7",h
R=json.loads(b); seen=set(); c=Counter()
for r in R:
    a,w,d,f=r
    assert type(a) is int and type(d) is int and a in (-1,0,1,2,3) and d in (-2,0,1,2,3) and type(w) is str and 1<=len(w)<=6 and set(w)<=set("0LPC") and all(type(x) is int and x>=0 for x in f)
    assert (a,w,d) not in seen; seen.add((a,w,d)); c["start" if a==-1 else "extend","finished" if d==-2 else "unfinished"]+=1; c[len(w)]+=1
    print(w,a,d,1,*f)
print("bytes",len(b),"SHA-256 as printed; rows",len(R),dict(c),file=sys.stderr)
