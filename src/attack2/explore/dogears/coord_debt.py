# Coordinator's own check: least max-debt (used labels strictly between the feet of a new bracket) over growth
# placements of the spider with k legs of length 2. Plain longest-first search from the definition.
import sys
sys.setrecursionlimit(10000)
def exists(k,D):
    m=2*k; # vertices: 0 centre, i (mid), k+i (leaf), i=1..k
    adj={0:list(range(1,k+1))}
    for i in range(1,k+1): adj[i]=[0,k+i]; adj[k+i]=[i]
    def rec(L,lab,used):   # lab: vertex->label ; place bracket of length L
        if L==0: return True
        for v,x in list(lab.items()):
            for w in adj[v]:
                if w in lab: continue
                for y in (x-L,x+L):
                    if 0<=y<=m and not used[y]:
                        a,b=min(x,y),max(x,y)
                        if sum(used[a+1:b])>D: continue
                        lab[w]=y; used[y]=True
                        if rec(L-1,lab,used): return True
                        del lab[w]; used[y]=False
        return False
    for v in adj:            # which vertex gets label 0, neighbour gets m
        for w in adj[v]:
            used=[False]*(m+1); used[0]=used[m]=True
            if rec(m-1,{v:0,w:m},used): return True
    return False
for k in range(3,int(sys.argv[1])+1):
    D=0
    while not exists(k,D): D+=1
    print(k,2*k+1,D,k//3,flush=True)
