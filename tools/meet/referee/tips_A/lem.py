def arr(f,g,m,t,rmax):
    s=f+g; out=[]
    def ok(blocks,pts):  # pts: (block index, position) of free points
        return all(blocks[i][0]+m<=x<=blocks[i][1]-m for i,x in pts) and all(b-a>=m for k,(a,b) in enumerate(blocks) if k not in G)
    if t==s: return True
    G={2}
    if m<=t and 2*t<=f-m and ok([(0,t),(t,f),(f,s)],[(1,2*t)]): return 'I'
    G={3}
    if 2*m<=t<=f-3*m and ok([(0,t),(t,t+m),(t+m,f),(f,s)],[(0,t-m),(2,t+2*m)]): return 'II'
    c=t-g-m; G={0}
    if g+3*m<=t<=g+f-2*m and ok([(0,g),(g,g+c),(g+c,g+c+m),(g+c+m,s)],[(3,g+c+2*m),(1,g+c-m)]): return 'III'
    r=g+f-t
    if m<=r<=rmax*m:
        a=max(g+m,r+m); p2=f-r-a; G={1}
        if ok([(0,p2),(p2,p2+g),(p2+g,p2+g+a),(p2+g+a,s)],[(2,p2+g+a-r),(0,p2+g-a+0)]) : return 'IV'
    return None
import itertools
for slack,rmax in ((8,3),(6,3),(6,2),(5,2)):
    bad=[]
    for m in range(2,9):
        for f in range(12*m,30*m):
            for g in range(0,f-slack*m+1):
                for t in range(m,f+g-m+1):
                    if not arr(f,g,m,t,rmax): bad.append((m,f,g,t)); break
                if len(bad)>3: break
            if len(bad)>3: break
        if len(bad)>3: break
    print(slack,rmax,bad[:4])
