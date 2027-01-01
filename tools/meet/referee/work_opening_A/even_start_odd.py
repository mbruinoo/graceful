"""Starts with the (only) feeder at an EVEN left number H when every other node has odd degree, so every
non-leaf has degree >= 3.  Pieces: one 'double claw' q1,q1'-q2-q3-q4-q5,q5' (the third neighbour of q3 is never
used, it may touch a busy node) and claws (a centre with 3 neighbours).  Rules as in even_start.py.
Then the start found is re-checked from the definition."""
import sys
def parts(edges,nodes):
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
    adj,cs=parts(edges,nodes)
    if len(edges)!=sum(len(c)-1 for c in cs): return False      # a cycle
    big=0
    for c in cs:
        I=[v for v in c if len(adj[v])>1]
        if any(len(adj[v])>3 for v in c) or len(I)>3: return False
        if len(I)<=1: continue
        big+=1
        if len(I)==2 and min(len(adj[v]) for v in I)>2: return False
        if len(I)==3:
            m=[v for v in I if sum(w in I for w in adj[v])==2]
            if len(m)!=1 or len(adj[m[0]])>2: return False
    return big<=1
def spares(edges,nodes):
    return [v[1] for v in nodes if v[0]=='R' and ok(edges+[(v,('new',0))],nodes+[('new',0)])]
def rec(h,edges,nodes,fed,used,P):
    global cnt; cnt+=1
    if found or cnt>2000000: return
    Y=h-H
    if Y>=1:
        R={v[1] for v in used if v[0]=='R'}
        if R<=set(range(Y)):
            fl=[('L',x) for x in range(H) if ('L',x) not in used]+[('R',y) for y in range(Y) if y not in R]
            s=spares(edges,nodes)+[y for c,y in fl if c=='R']
            if s: found.append((Y,list(edges),sorted(fed),s,fl)); return
    if h==P: return
    y=h-H
    if y>=0 and ('R',y) not in used: rec(h+1,edges,nodes,fed|{y},used|{('R',y)},P)
    for x in range(h+1):
        a,b=('L',x),('R',h-x)
        if x==H or b[1] in fed: continue
        new=[v for v in (a,b) if v not in used]
        if ok(edges+[(a,b)],nodes+new): rec(h+1,edges+[(a,b)],nodes+new,fed,used|set(new),P)
for H in (2,4,6):
    for P in range(H+2,H+14):
        found=[]; cnt=0; rec(0,[],[],frozenset(),frozenset(),P)
        if found: break
    print('H',H,'places tried to',P,'states',cnt,found[:1] or 'none')
    for Y,E,fed,s,fl in found:
        pl=sorted([a[1]+b[1] for a,b in E]+[H+y for y in fed]); assert pl==list(range(Y+H)),pl
        L=[a[1] for a,b in E]+[x for c,x in fl if c=='L']; assert set(range(H))<=set(L) and H not in L
        assert set(range(Y))==set(b[1] for a,b in E)|set(fed)|{x for c,x in fl if c=='R'}
