"""python3 alpha_final.py leftover_words whole.txt : every leftover word is (0P)^k 0 with k odd, or has a tested alpha-labelling,
or a complete search (genlist whole) found none.  Then the trees without one, by nodes.  Parity: n=4k+3, all nodes of 2 edges on one side."""
import sys
from collections import defaultdict
from check import tree,classes
from encode_canon import canon,toadj
st={}
for line in open(sys.argv[2]):
    p=line.split(); st[p[0]]=int(p[3])
    if p[3]=="1":
        f=list(map(int,p[4:])); n,E=tree(p[0],1,1); c=classes(n,E)
        for x in (0,1): assert sorted(f[v] for v in range(n) if c[v]==x)==list(range(c.count(x)))
        assert sorted(f[u]+f[v] for u,v in E)==list(range(n-1))
no=defaultdict(dict); fam=0; ok=0; open_=[]
for w in open(sys.argv[1]).read().split():
    k=len(w)//2; f=w=="0P"*k+"0"
    if f:
        assert k%2==1; fam+=1; n,E=tree(w,1,1); d=[0]*n
        for u,v in E: d[u]+=1; d[v]+=1
        c=classes(n,E); assert len({c[v] for v in range(n) if d[v]==2})==1
        B=[v for v in range(n) if d[v]!=2]; b=len(B)
        assert (sum(range(n-1))-sum(range(b)))%2==1     # sums of all edges against places of the odd side: parities differ
    elif st.get(w)==1: ok+=1; continue
    elif st.get(w)!=0: open_.append(w); continue
    n,E=tree(w,1,1); no[n].setdefault(canon(toadj(n,E)),[]).append(w)
print("leftover words with an alpha-labelling",ok,"family words",fam,"undecided",open_)
for n in sorted(no): print(n,"nodes:",len(no[n]),"trees",[" = ".join(v) for v in no[n].values()])
