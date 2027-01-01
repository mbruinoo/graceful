"""Section 7: from a graceful labelling take some windows apart; the missing numbers and lengths have the parity Lemma R asks for
exactly when the even-degree rule (leaf) or odd-degree rule (path) holds.  Partial labellings need not be completable: numbers of placed
nodes are random, lengths of placed edges may even repeat (only sums matter, lengths are replaced by their sum)."""
import random
rnd=random.Random(1); good=0
for it in range(20000):
    n=rnd.randint(8,30); par=[None]+[rnd.randrange(max(0,i-rnd.choice([1,2,9])),i) for i in range(1,n)]
    nb=[[] for _ in range(n)]
    for i in range(1,n): nb[i].append(par[i]); nb[par[i]].append(i)
    num=list(range(n)); rnd.shuffle(num); N=n-1; X=rnd.randint(0,5)
    deg=[len(x) for x in nb]
    for kind in 'LP':
        gone=set(); ends=0
        if kind=='L':
            used=set()
            for v in range(n):
                if deg[v]==1 and nb[v][0] not in used and deg[nb[v][0]]>1 and rnd.random()<.6: gone.add(v); used.add(nb[v][0]); ends+=num[nb[v][0]]-X+num[v]-X
            rule=sum(num[v] for v in range(n) if deg[v]%2==0)%2==0
        else:
            for x in range(n):
                for y in nb[x]:
                    if x<y and deg[x]==deg[y]==2 and not ({x,y}|set(nb[x])|set(nb[y]))&gone:
                        a=[q for q in nb[x] if q!=y][0]; b=[q for q in nb[y] if q!=x][0]
                        gone|={x,y}; ends+=num[a]-X+num[b]-X
            rule=(sum(num[v] for v in range(n) if deg[v]%2)-N*(N+1)//2)%2==0
        if not gone: continue
        placed=sum(abs(num[i]-num[par[i]]) for i in range(1,n) if i not in gone and par[i] not in gone)
        D=N*(N+1)//2-placed
        assert ((D-ends)%2==0)==rule; good+=1
print(good,'random cases: the congruence holds exactly when the rule does')
