# the class as worded (from the tree itself) against the class as coded (words). usage: class.py n
import sys, networkx as nx
n=int(sys.argv[1]); worded=0; coded=set(); total=0
def inU(w):
    if '000' in w: return False
    for e in (0,1):
        m=mx=0
        for i in range(1,len(w)-1):
            if w[i]=='0': m=max(0,m+(-1 if i%2==e else 1)); mx=max(mx,m)
        if mx<=1: return True
    return False
def words(n):
    st=['']
    while st:
        w=st.pop(); k=len(w)+w.count('1')
        if k==n: yield w; continue
        if k<n: st+= [w+'0',w+'1']
for w in words(n):
    if len(w)>=3 and w[:2]!='00' and w[-2:]!='00' and w<=w[::-1] and inU(w): coded.add(w)
for T in nx.nonisomorphic_trees(n):
    if max(d for _,d in T.degree())>3: continue
    I=T.subgraph([v for v in T if T.degree(v)>1])
    if I.number_of_nodes()<2 or max(d for _,d in I.degree())>2: continue
    a=next(v for v in I if I.degree(v)==1); path=list(nx.dfs_preorder_nodes(I,a)); total+=1
    mark=[0]+[1 if T.degree(v)==2 else 0 for v in path[1:-1]]+[0]
    if any(mark[i]and mark[i+1]and mark[i+2] for i in range(len(mark)-2)): continue
    ok=False
    for O in (0,1):
        if all(sum((1 if k%2==O else -1) for k in range(i,j) if mark[k])<=1 for i in range(len(mark)) for j in range(i+1,len(mark)+1)): ok=True
    worded+=ok
print(n,'caterpillars',total,'in the class as worded',worded,'words',len(coded))
