"""Starts for route B with the first feeder at an EVEN left number H.
Pieces allowed: at most MAXBIG pieces that are part of a path of 5 nodes, others part of a path of 3 nodes.
Places are paid in order; place h by feeder H with a neighbour at right h-H, or by an edge of a piece.
Wanted: left 0..H-1 used, right 0..Y-1 used and none beyond, places 0..Y+H-1 paid once,
and a right node that still has one unplaced neighbour (the v_0 of the page).
Fillers (the centre of an unused 3-node piece, placed with no edge) may fill any slot left over."""
import sys
def comps(edges,nodes):
    adj={v:[] for v in nodes}
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    seen=set(); out=[]
    for v in nodes:
        if v in seen: continue
        st=[v]; seen.add(v); c=[]
        while st:
            u=st.pop(); c.append(u)
            for w in adj[u]:
                if w not in seen: seen.add(w); st.append(w)
        out.append(c)
    return adj,out
def ok(edges,nodes):
    adj,cs=comps(edges,nodes)
    if any(len(a)>2 for a in adj.values()): return None
    big=[c for c in cs if len(c)>3]
    if len(big)>MAXBIG or any(len(c)>5 for c in big): return None
    if len(edges)!=sum(len(c)-1 for c in cs): return None
    return adj,cs
def spare(edges,nodes):
    """right nodes that can still have an unplaced neighbour inside their piece"""
    adj,cs=ok(edges,nodes); big=sum(len(c)>3 for c in cs)>=MAXBIG; r=[]
    for c in cs:
        for v in c:
            if v[0]=='R' and len(adj[v])==1:
                cap=5 if (len(c)>3 or not big) else 3
                if len(c)<cap: r.append(v[1])
    return r
found=[]; cnt=0; MAXBIG=1
def rec(h,H,edges,nodes,fed,used,P):
    global cnt; cnt+=1
    if found: return
    Y=h-H
    if Y>=1:
        R={v[1] for v in used if v[0]=='R'}
        if R<=set(range(Y)):
            fl=[('L',x) for x in range(H) if ('L',x) not in used]+[('R',y) for y in range(Y) if y not in R]
            s=spare(edges,nodes)+[y for c,y in fl if c=='R']
            if s: found.append((len(nodes)+len(fl),H,Y,list(edges),sorted(fed),s,fl)); return
    if h==P: return
    y=h-H
    if y>=0 and ('R',y) not in used:
        rec(h+1,H,edges,nodes,fed|{y},used|{('R',y)},P)
    for x in range(h+1):
        a,b=('L',x),('R',h-x)
        if x==H or b[1] in fed: continue
        new=[v for v in (a,b) if v not in used]
        e2=edges+[(a,b)]; n2=nodes+new
        if ok(e2,n2): rec(h+1,H,e2,n2,fed,used|set(new),P)
for MAXBIG in (1,9):
  for H in (1,2,3,4,5,6,8):
    for P in range(H+3,H+15,3):
        found.clear(); cnt=0; rec(0,H,[],[],frozenset(),frozenset(),P)
        if found or cnt>300000: break
    print('pieces of 5: at most',MAXBIG,' H',H,' places tried to',P,' states',cnt,' start' if found else ' none',end='')
    for f in found[:1]: print(': Y',f[2],'edges (left,right)',[(a[1],b[1]) for a,b in f[3]],'fed',f[4],'spare at right',f[5],'fillers',f[6],end='')
    print()
