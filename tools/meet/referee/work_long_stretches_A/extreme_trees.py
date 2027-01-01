# tree families and the coordinates of section 6.3 (shared by extreme.py and width.py)
import random
def grid(adj,root,block):
    ch={};order=[root];par={root:None}
    for v in order:
        ch[v]=[w for w in adj[v] if w!=par[v] and w!=block]
        for w in ch[v]: par[w]=v;order.append(w)
    num={};q=[root]
    for v in q:
        num[v]=len(num); q+= [w for w in ch[v] if ch[w]]
    co={v:2*i for v,i in num.items()} if ch[root] else {root:0}
    j=0;last=None
    for v in q:
        for w in ch[v]:
            if not ch[w]: j+=1;co[w]=2*num[v]+2*j+1;last=w
    return ch,par,co,last
def tree(edges):
    adj={}
    for a,b in edges: adj.setdefault(a,[]).append(b);adj.setdefault(b,[]).append(a)
    return adj
star=lambda m:[(0,i) for i in range(1,m+1)]
def cat(s): # caterpillar with every branch node of degree 3
    ed=[];last=0;c=1
    for _ in range(s): ed+=[(last,c),(last,c+1)];last=c;c+=2
    ed.append((0,c));return ed
def rnd(m):
    ed=star(3);deg={0:3,1:1,2:1,3:1};c=4
    while len(ed)<m:
        v=random.choice([x for x in deg if deg[x]==1]) if random.random()<.6 else random.choice(list(deg))
        for _ in range(2 if deg[v]==1 else 1): ed.append((v,c));deg[v]+=1;deg[c]=1;c+=1
    return ed
