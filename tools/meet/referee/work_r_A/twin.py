# twin.py OPEN JOINT... : for every open code finds a checked joint line of the same tree with a smaller hub on a's node, slides twins in beside a (sibling lemma, README 28) up to the wanted size,
# and prints the full line in the format of find, to be checked again from the definition by chk.py.  Without a joint line: formulas.txt (one hub).
import sys
from lib import *
sys.path.insert(0,'.')
J={}
def shape(t,hub):   # code with the hub's leaves counted: replace the hub node by its other children + marker
    return t
def grow(s,x,k):
    par,tag=flat(s); a=tag.index('{'); n=len(par); E=[[i,par[i]] for i in range(1,n)]; X=list(x); w=par[a]
    for _ in range(k):
        g=X[a]; h=g+1 if X[w]<g else g
        X=[q+(q>=h) for q in X]; par.append(w); tag.append('('); X.append(h)
    # code + labels in preorder
    kid=[[] for _ in par]
    for i in range(1,len(par)): kid[par[i]].append(i)
    out=[];lab=[]
    def go(u):
        c=tag[u] if tag[u]!='{' else '('; out.append(c);lab.append(X[u])
        for v in kid[u]: go(v)
        out.append(R[c])
    go(0); return ''.join(out),lab
L=[]
for f in sys.argv[2:]:
    for l in open(f):
        t=l.split()
        if len(t)>2 and '{' in t[0]: L.append((t[0],list(map(int,t[2].split(',')))))
for l in open(sys.argv[1]):
    o=l.split()[0]; n=len(o)//2; co=enc(parse(o)); hit=None
    for s,x in sorted(L,key=lambda z:len(z[0])):
        k=n-len(s)//2
        if k<0: continue
        assert check(s,x,True)
        s2,x2=grow(s,x,k)
        if enc(parse(s2))==co: hit=(s2,x2,len(s)//2); break
    print(o if not hit else hit[0],'?' if not hit else 'YES',*([] if not hit else [','.join(map(str,hit[1]))]))
