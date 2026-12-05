# Independent brute force for M=1 (n=10): all bijections vertex->0..9, count growth placements,
# divide by |Aut| = 3! = 6 (stems permuted; one leaf per hub). Compare with s32search (8).
import itertools
E=[(0,1),(0,2),(0,3),(1,4),(2,5),(3,6),(4,7),(5,8),(6,9)]  # c=0, mids 1-3, hubs 4-6, leaves 7-9
cnt=0
for p in itertools.permutations(range(10)):
    L=[abs(p[a]-p[b]) for a,b in E]
    if len(set(L))!=9: continue
    order=sorted(range(9),key=lambda i:-L[i]); met=set(E[order[0]]); ok=True
    for i in order[1:]:
        a,b=E[i]
        if (a in met)==(b in met): ok=False;break
        met|={a,b}
    cnt+=ok
print('labelled',cnt,'up to automorphism',cnt/6)
