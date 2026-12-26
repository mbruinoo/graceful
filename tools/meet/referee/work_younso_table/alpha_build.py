"""python3 alpha_build.py hard.txt table.txt alphastarts.txt [more rows]: build the labelling of each word in hard.txt, of every word of
length <= 7 and of 2000 random words of 8 to 100 letters from alpha start rows, and test on the whole tree: graceful, and some c with every edge
joining a label <= c to a label > c.  Words without a parse are counted (short ones and the 0/P family are expected)."""
import sys,random,itertools
from collections import defaultdict,Counter
from check import tree,classes,label,rowok,A,F,S
rows=defaultdict(dict); K=0
for i,file in enumerate(sys.argv[2:]):
    for line in open(file):
        p=line.split(); w,a,b=p[0],int(p[1]),int(p[2])
        if p[3]!="1" or (i==0 and a==S): continue
        f=list(map(int,p[4:])); K=max(K,len(w))
        if a<0:
            a=S; n,E=tree(w,1,b==F); c=classes(n,E); k=c.count(1); f=[k+f[v] if c[v]==0 else k-1-f[v] for v in range(n)]
        assert rowok(w,a,b,f); rows[(w,a)].setdefault(b,f)
def test(w):
    lab=label(w,rows,K,True)            # asserts graceful on the whole tree
    if lab is None: return None
    E=[((k,0),(k+1,0)) for k in range(len(w)-1)]+[("l",(0,0)),((len(w)-1,0),"r")]
    for k,ch in enumerate(w):
        if ch!="0": E.append(((k,0),(k,1)))
        if ch in "PC": E.append(((k,1),(k,2)))
        if ch=="C": E.append(((k,1),(k,3)))
    lo=[min(lab[u],lab[v]) for u,v in E]; hi=[max(lab[u],lab[v]) for u,v in E]
    assert max(lo)<min(hi),w
    return len(lab)
hard=open(sys.argv[1]).read().split(); r={w:test(w) for w in hard}
print("hard words",len(hard),"built and tested",sum(v is not None for v in r.values()),"nodes",sorted(v for v in r.values() if v))
no=[]; ok=0
for m in range(1,8):
    for t in itertools.product(A,repeat=m):
        w="".join(t)
        if test(w) is None: no.append(w)
        else: ok+=1
print("length 1..7: built",ok,"no parse",no)
rnd=random.Random(3); ok=0; no=[]; big=0
for _ in range(2000):
    wt=[rnd.random()**3+.001 for _ in A]; w="".join(rnd.choices(A,wt,k=rnd.randint(8,100))); n=test(w)
    if n: ok+=1; big=max(big,n)
    else: no.append(w)
print("random: built",ok,"largest nodes",big,"no parse",no)
