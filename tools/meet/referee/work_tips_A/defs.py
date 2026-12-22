# defs.py : definitions only (referee A).  A line = dict node -> slot; a tree = list of edges.
def graceful(E,s):
    n=len(s)
    if len(E)!=n-1 or set(s.values())!=set(range(n)): return False
    if {abs(s[a]-s[b]) for a,b in E}!=set(range(1,n)): return False
    adj={u:[] for u in s}
    for a,b in E: adj[a].append(b); adj[b].append(a)
    seen={next(iter(s))}; st=list(seen)
    while st:
        for w in adj[st.pop()]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen)==n
def comes_off(E,s,y):                      # delete y, close the slot, test again: no bracket rule used
    return graceful([e for e in E if y not in e],{u:x-(x>s[y]) for u,x in s.items() if u!=y})
def throat(E,s):                           # c = first slot right of the gap that every arc passes over, or None
    c=min(max(s[a],s[b]) for a,b in E)
    return c if max(min(s[a],s[b]) for a,b in E)<c else None
def depth(s,q,c): return c-1-s[q] if s[q]<c else s[q]-c
def between(s,y,q,c): return s[q]<s[y]<c or c<=s[y]<s[q]
def put(E,s,q,legs,c):                     # legs: lists of slots counted from q (q=0, towards the gap)
    M=sum(map(len,legs)); left=s[q]<c; E=list(E); t={u:x+(M if x>=c else 0) for u,x in s.items()}; k=max(s)+1; new=[]
    for l in legs:
        p=q; ids=[]
        for x in l: t[k]=t[q]+x if left else t[q]-x; E.append((p,k)); p=k; ids.append(k); k+=1
        new.append(ids)
    return E,t,new
def filling_ok(legs,t):                    # slots t+1..t+M once, lengths 1..M once
    M=sum(map(len,legs)); S=sorted(x for l in legs for x in l); L=sorted(d for l in legs for d in [l[0]]+[abs(a-b) for a,b in zip(l,l[1:])])
    return S==list(range(t+1,t+M+1)) and L==list(range(1,M+1))
def random_throat_line(n,c,rnd,steps):     # start: a random zigzag; then move one arc at a time along its rail, keeping a tree and the throat
    a,b=c-1,c; arcs={1:(a,b)}
    for L in range(2,n):
        if a>0 and (b==n-1 or rnd.random()<.5): a-=1
        else: b+=1
        arcs[L]=(a,b)
    for _ in range(steps):
        L=rnd.randrange(2,n); lo,hi=max(0,c-L),min(c-1,n-1-L)
        if lo==hi: continue
        adj=[[] for _ in range(n)]
        for k,(x,y) in arcs.items():
            if k!=L: adj[x].append(y); adj[y].append(x)
        side=[False]*n; side[0]=True; st=[0]
        while st:
            for w in adj[st.pop()]:
                if not side[w]: side[w]=True; st.append(w)
        i=rnd.choice([i for i in range(lo,hi+1) if side[i]!=side[i+L]]); arcs[L]=(i,i+L)
    return list(arcs.values()),{u:u for u in range(n)}
