# pdlib.py: rooted trees written as nested brackets, root = v.  parse -> parent list in reading order (node 0 = v); leaf classes under symmetries fixing v
import sys
sys.setrecursionlimit(10000)
def parse(s):
    par=[];st=[]
    for c in s:
        if c=='(': par.append(st[-1] if st else -1); st.append(len(par)-1)
        elif c==')': st.pop()
    return par
def kids(par):
    K=[[] for _ in par]
    for i,p in enumerate(par):
        if p>=0: K[p].append(i)
    return K
def codes(par):
    K=kids(par);C=['']*len(par)
    for i in range(len(par)-1,-1,-1): C[i]='('+''.join(sorted((C[j] for j in K[i]),reverse=True))+')'
    return C
def classes(par):
    """list of leaf classes; two leaves are alike iff the chains of branch codes from v down to them agree"""
    K=kids(par);C=codes(par);key=[None]*len(par);cl={}
    for i in range(len(par)):
        key[i]=(C[i],) if par[i]<0 else key[par[i]]+(C[i],)
        if not K[i] and i: cl.setdefault(key[i],[]).append(i)
    return list(cl.values())
def canon(edges,v):
    A={}
    for a,b in edges: A.setdefault(a,[]).append(b);A.setdefault(b,[]).append(a)
    order=[(v,None)]
    for x,p in order: order+=[(y,x) for y in A[x] if y!=p]
    C={}
    for x,p in reversed(order): C[x]='('+''.join(sorted((C[y] for y in A[x] if y!=p),reverse=True))+')'
    return C[v]
def eds(par): return [(p,i) for i,p in enumerate(par) if p>=0]
def degs(par):
    d=[0]*len(par)
    for a,b in eds(par): d[a]+=1;d[b]+=1
    return d
def maxroots(par):
    d=degs(par);return sorted({canon(eds(par),x) for x in range(len(par)) if d[x]==max(d)})
