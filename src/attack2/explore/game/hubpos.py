# Random play at n: mean degree of the vertex with label c, by tenths of the label range. Usage: python3 hubpos.py 80 3000
import random,sys
n=int(sys.argv[1]); G=int(sys.argv[2]); m=n-1; random.seed(7)
tot=[0.0]*n; done=0
for g in range(G):
    used=[False]*n; used[0]=used[m]=True; deg=[0]*n; deg[0]=deg[m]=1; ok=True
    for k in range(m-1,0,-1):
        mv=[(x,y) for x in range(1,m) if not used[x] for y in (x+k,x-k) if 0<=y<=m and used[y]]
        if not mv: ok=False; break
        x,y=random.choice(mv); used[x]=True; deg[x]+=1; deg[y]+=1
    if ok:
        done+=1
        for i in range(n): tot[i]+=deg[i]
b=10
for t in range(b):
    lo,hi=t*n//b,(t+1)*n//b
    print(f"labels {lo:3d}-{hi-1:3d}: mean degree {sum(tot[lo:hi])/done/(hi-lo):.3f}")
print("label 0:",tot[0]/done," label m:",tot[m]/done, " label m//2:", tot[m//2]/done)
