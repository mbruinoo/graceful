import random,sys
def rand_tree(n,r):
    s=[r.randrange(n) for _ in range(n-2)];deg=[1]*n
    for v in s: deg[v]+=1
    E=[]
    for v in s:
        u=min(i for i in range(n) if deg[i]==1);E+= [u,v];deg[u]-=1;deg[v]-=1
    return E+[i for i in range(n) if deg[i]==1]
if __name__=="__main__":
    n,k=int(sys.argv[1]),int(sys.argv[2]); r=random.Random(n)
    for _ in range(k): print(*rand_tree(n,r))
