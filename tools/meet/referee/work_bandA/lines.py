# graceful lines of trees on n dots, as edge lists of slot pairs (own enumerator)
def graceful_lines(n):
    out=[]; par=list(range(n)); starts=[0]*(n-1)
    def find(x):
        while par[x]!=x: x=par[x]
        return x
    def rec(i):
        if i==n-1:
            out.append([(starts[j], starts[j]+(n-1-j)) for j in range(n-1)]); return
        d=n-1-i
        for a in range(0,n-d):
            x,y=find(a),find(a+d)
            if x==y: continue
            par[x]=y; starts[i]=a; rec(i+1); par[x]=x
    rec(0); return out
