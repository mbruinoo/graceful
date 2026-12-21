import sys
def grace(line, edges):
    pos = {v: i for i, v in enumerate(line)}
    Ls = sorted(abs(pos[u] - pos[v]) for u, v in edges if u in pos and v in pos)
    return Ls == list(range(1, len(line)))
def core(L):
    # w on top, p1 on slot 2, p2 top-1, ... ; B on 0, A on 1
    P=['w']+['p%d'%i for i in range(1,L+1)]
    M=len(P); mid=[None]*M
    for i,q in enumerate(P):
        if i%2==0: mid[M-1-i//2]=q
        else: mid[i//2]=q
    return ['B','A']+mid
def run(a,L,cap=40):
    edges=[('A','w'),('B','w'),('w','p1')]+[('p%d'%i,'p%d'%(i+1)) for i in range(1,L)]
    line=core(L); assert grace(line,edges),line
    res=[]
    def dfs(line,t,hist):
        if len(res)>=cap: return
        if t>a:
            if line[0]=='B' or line[-1]=='B': res.append(hist)
            return
        e2=edges+[('A','x%d'%s) for s in range(1,t+1)]+[('B','y%d'%s) for s in range(1,t+1)]
        m=len(line)
        for s1 in range(m+2):
            for s2 in range(m+2):
                if s1==s2: continue
                nl=list(line)
                for v,s in sorted([('x%d'%t,s1),('y%d'%t,s2)],key=lambda z:z[1]): nl.insert(s,v)
                if grace(nl,e2): dfs(nl,t+1,hist+[(s1,s2)])
    dfs(line,1,[])
    return res
for L in map(int,sys.argv[2].split(',')):
    for a in map(int,sys.argv[1].split(',')):
        r=run(a,L); print(L,a,len(r),r[:3])
