"""Row test, from the definitions only.  python3 -I rows.py DATA_DIR OUT
DATA_DIR holds the claim's blocks.txt, trees.txt, frontier.txt (not in this repository: licence).
Tests every row as a labelled piece; writes OUT, one row per line: kind source word target alpha labels...
kind B: a block (source = number of the first spine node in its colour, target = last spine node counted from the top of its colour).
kind T: a whole tree with the cap (target = label of the last spine node); alpha = 1 if one gap is under every arc AND
the last spine node is 'target' from the outer end of its own side."""
import sys, collections
AB = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+"
CARRY = {'0':(0,0),'1':(0,1),'2':(0,2),'3':(0,3),'4':(1,1),'5':(1,2),'6':(1,3),'7':(2,2),'8':(2,3),'9':(3,3),'a':(1,),'b':(2,),'c':(3,),'d':(0,),'e':()}
def tree(word, cap):
    """edges, spine.  Order of nodes: cap, then spine node, first branch top, its leaves, second branch top, its leaves."""
    E=[]; n=0; last=None; spine=[]
    if cap: last=0; n=1
    for ch in word:
        v=n; n+=1; spine.append(v)
        if last is not None: E.append((last,v))
        last=v
        for k in CARRY[ch]:
            h=n; n+=1; E.append((v,h))
            for _ in range(k): E.append((h,n)); n+=1
    return n,E,spine
def colours(n,E):
    adj=[[] for _ in range(n)]
    for u,v in E: adj[u].append(v); adj[v].append(u)
    c=[-1]*n; c[0]=0; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if c[v]<0: c[v]=1-c[u]; st.append(v)
    assert min(c)>=0 and len(E)==n-1 and max(map(len,adj),default=0)<=4
    return c
def graceful(n,E,f): return sorted(f)==list(range(n)) and sorted(abs(f[u]-f[v]) for u,v in E)==list(range(1,n))
def gap(n,E,f):
    """number of nodes left of a gap that is under every arc, or None"""
    if n==1: return 1
    lo=max(min(f[u],f[v]) for u,v in E); hi=min(max(f[u],f[v]) for u,v in E)
    return lo+1 if lo<hi else None
def block_ok(a,w,b,f):
    n,E,sp=tree(w,False)
    if len(f)!=n: return False
    c=colours(n,E)
    for s in (0,1):
        if sorted(f[v] for v in range(n) if c[v]==s)!=list(range(c.count(s))): return False
    return sorted(f[u]+f[v] for u,v in E)==list(range(n-1)) and f[sp[0]]==a and c.count(c[sp[-1]])-1-f[sp[-1]]==b
def tree_alpha(n,E,f,p,v):
    k=gap(n,E,f)
    return k is not None and p==(f[v] if f[v]<k else n-1-f[v])
def main():
    D,out=sys.argv[1:3]; bad=0; cnt=collections.Counter(); seen=collections.Counter(); o=open(out,"w"); mx=0
    for r in open(D+"/blocks.txt").read().split():
        k,z=r.split(":"); a,w,b=int(k[0]),k[1:-1],int(k[-1]); f=[AB.index(x) for x in z]; cnt["B"]+=1; seen["B"+k]+=1; mx=max(mx,len(w))
        if not block_ok(a,w,b,f): bad+=1; print("WRONG block",k); continue
        print("B",a,w,b,1,*f,file=o); cnt["port in %d"%a]+=1; cnt["port out %d"%b]+=1
    print("longest block word",mx); mx=0
    for r in open(D+"/trees.txt").read().split():
        k,z=r.split(":"); a,w=int(k[0]),k[1:]; f=[AB.index(x) for x in z]; cnt["T"]+=1; seen["T"+k]+=1; n,E,sp=tree(w,True); mx=max(mx,n); colours(n,E)
        if len(f)!=n or not graceful(n,E,f) or f[sp[-1]]!=a: bad+=1; print("WRONG tree",k); continue
        al=tree_alpha(n,E,f,a,sp[-1]); cnt["T alpha"]+=al; print("T","S",w,a,int(al),*f,file=o)
    print("largest tree row",mx,"nodes"); print(dict(cnt)); print("wrong rows",bad,"repeated keys",sum(v>1 for v in seen.values()))
if __name__=="__main__": main()
