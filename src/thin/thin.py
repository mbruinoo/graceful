# thin.py N COUNT SEED LEAVES: random thin trees on N dots: a random tree with exactly LEAVES leaves and no 2-valent dots (random leaf attachments), then random edges subdivided up to N dots
import sys,random
N,C,S,K=map(int,sys.argv[1:5]);R=random.Random(S);out=set()
while len(out)<C:
    # random homeomorphically irreducible tree with K leaves: add leaves one at a time, on an inner dot or on a new dot inside an edge
    E=[(0,1),(0,2),(0,3)];n=4;L=3
    while L<K:
        if R.random()<.35:
            inner=sorted({a for a,b in E}); a=R.choice(inner)
        else:
            i=R.randrange(len(E));x,y=E[i];a=n;n+=1;E[i]=(x,a);E.append((a,y))
        E.append((a,n));n+=1;L+=1
    if n>N: continue
    w=[R.random()**3 for _ in E]          # uneven lengths: a few long bare paths
    ln=[1]*len(E)
    for _ in range(N-n): ln[R.choices(range(len(E)),w)[0]]+=1
    F=[]
    for (x,y),l in zip(E,ln):
        p=x
        for j in range(l-1): F.append((p,n));p=n;n+=1
        F.append((p,y))
    out.add(' '.join('%d-%d'%e for e in F))
print('\n'.join(sorted(out)))
