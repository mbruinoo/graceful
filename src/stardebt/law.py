"""The receipt law, second program: python3 law.py n [dump of ./chain n]. A receipt (centre, joint, leaves) occurs in some solution of some tree
exactly when no single length it leaves unpaid is blocked. Without a dump the solutions are listed here from the definition."""
import sys, itertools, networkx as nx
n=int(sys.argv[1]); seen={}
flip=lambda t:(n-1-t[0],n-1-t[1],tuple(sorted(n-1-x for x in t[2])))
if len(sys.argv)>2:
    for l in open(sys.argv[2]):
        k,S,c,a=map(int,l.split()[:4]); t=(c,a,tuple(x for x in range(n) if S>>x&1 and x!=c)); seen.setdefault(k,set()).update((t,flip(t)))
else:
    for pos in itertools.product(*[range(n-l) for l in range(n-1,0,-1)]):
        G=nx.Graph([(p,p+l) for p,l in zip(pos,range(n-1,0,-1))])
        if len(G)<n or not nx.is_connected(G): continue
        e=nx.eccentricity(G); d=max(e.values())
        if d<=2: continue
        for c in {next(iter(G[v])) for v in G if e[v]==d}:
            L=tuple(sorted(w for w in G[c] if G.degree(w)==1)); a=next(w for w in G[c] if w not in L); seen.setdefault(len(L),set()).add((c,a,L))
for k in (1,2,3):
    good=set(); legal=0
    for c,a in itertools.permutations(range(n),2):
        for L in itertools.combinations([x for x in range(n) if x not in(c,a)],k):
            D={abs(c-x) for x in L}|{abs(c-a)}
            if len(D)<k+1: continue
            legal+=1; R=set(range(n))-set(L)-{c}
            if all(l in D or any(x+l in R for x in R) for l in range(1,n)): good.add((c,a,L))
    s=seen.get(k,set()); print(n,'leaves',k,'legal',legal,'not blocked',len(good),'occur',len(s),'occur though blocked',len(s-good),'never though not blocked',len(good-s))
