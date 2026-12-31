# Referee A: check an edge list of the picture tree. Input lines 'EDGES [...]', 'RED [...]', 'BLUE [...]' on stdin.
import sys,ast
d={l.split(' ',1)[0]:ast.literal_eval(l.split(' ',1)[1]) for l in sys.stdin if l.split(' ')[0] in('EDGES','RED','BLUE')}
E,R,B=d['EDGES'],d['RED'],d['BLUE'];n=len(E)+1;adj={v:set() for v in range(n)}
for a,b in E:adj[a].add(b);adj[b].add(a)
seen={0};st=[0]
while st:
    for u in adj[st.pop()]:
        if u not in seen:seen.add(u);st.append(u)
assert len(seen)==n and sorted(abs(a-b) for a,b in E)==list(range(1,n))
assert set(R)|set(B)<=set(E)
rn={x for e in R for x in e};rd={v:[u for u in rn if (min(u,v),max(u,v)) in set(R)] for v in rn}
forks=[v for v in rn if len(adj[v])==3 and sum(len(adj[u])==1 for u in adj[v])==2]
print('nodes',n,'tree and graceful; red edges',len(R),'blue',len(B),'forks in the whole tree among red nodes',len(forks),'front lengths = 45 longest + 46th odd:',sorted(n-1-abs(a-b) for a,b in R+B)==list(range(45))+[46])
