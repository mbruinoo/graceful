# Coordinator's own check: build S(J,A,M) from a stored core, test the tree definition directly.
import json,sys
def build(C,M):
    J,A,q=C["J"],C["A"],C["q"]; m=J*(A+M); R=M-q; ht=A%2==1
    edges=[]; labs=[0]
    for path,leaves,d in C["core"]:
        prev=0
        for k,c in enumerate(path,1):
            v=m-c if k%2 else c; edges.append((prev,v)); labs.append(v); prev=v
        h=path[-1]
        for same,c in leaves:
            top = ht if same else not ht
            v=m-c if top else c; edges.append((prev,v)); labs.append(v)
        for t in range(R):
            c=h+d+J*t; v=m-c if ht else c; edges.append((prev,v)); labs.append(v)
    return m,edges,labs
def ok(C,M):
    J,A=C["J"],C["A"]; m,edges,labs=build(C,M)
    if sorted(labs)!=list(range(m+1)): return False
    if sorted(abs(a-b) for a,b in edges)!=list(range(1,m+1)): return False
    adj={}
    for a,b in edges: adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
    # shape: centre deg J, J paths of A vertices, hub has M leaves
    if len(adj[0])!=J: return False
    stack=[(0,None,m+1,0)]; seen=0
    while stack:
        v,p,pl,dep=stack.pop(); seen+=1
        ch=[w for w in adj[v] if w!=p]
        if dep==0: want=J
        elif dep<A: want=1
        elif dep==A: want=M
        else: want=0
        if len(ch)!=want: return False
        for w in ch:
            l=abs(v-w)
            if l>=pl: return False
            stack.append((w,v,l,dep+1))
    return seen==m+1
if __name__=="__main__":
    tot=0
    for f in sys.argv[1:]:
        last={}
        for line in open(f):
            C=json.loads(line); last[C["J"]]=C
        bad=[]
        for J,C in sorted(last.items()):
            for M in range(C["q"],C["q"]+60):
                tot+=1
                if not ok(C,M): bad.append((J,M))
        print(f,"J:",sorted(last),"bad:",bad[:5])
    print("placements checked",tot)
