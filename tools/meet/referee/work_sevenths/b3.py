from lib import *
def build(k,s):
    n,E=endtree(k,0,0,s,0)   # copies first, then paths
    x={0:0};y={};v=1;K=s+k;a=s+3*k+1
    for j in range(1,k+1):
        c=v;v+=1;y[c]=s+j-1
        for h in (1,2,3):
            m=3*(j-1)+h-1; vv=v;w=v+1;v+=2
            x[vv]=s+m+1; y[w]=K+(m if k%2 else (m+1)%(3*k))
    for i in range(1,s+1):
        p=v;e=v+1;v+=2;y[p]=i-1;x[e]=i
    f=[a-1-x[u] if u in x else a+y[u] for u in range(n)]
    return n,E,f
