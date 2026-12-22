"""Balance sum on every line with a gap (one arc per sum, no ring) on n nodes; every alpha-labelling of every tree occurs here."""
import sys
def run(n):
    c=bad=0
    for f in range(1,n):
        g=n-f; d=[0]*n
        def rec(s,comp):
            nonlocal c,bad
            if s==n-1:
                c+=1
                t=sum((d[i]-1)*(2*i-f+1) for i in range(f) if d[i]>1)+sum((d[f+j]-1)*(2*j-g+1) for j in range(g) if d[f+j]>1)
                bad+=t!=0; return
            for i in range(max(0,s-g+1),min(f-1,s)+1):
                a,b=i,f+s-i; x,y=comp[a],comp[b]
                if x==y: continue
                d[a]+=1;d[b]+=1; rec(s+1,[x if z==y else z for z in comp]); d[a]-=1;d[b]-=1
        rec(0,list(range(n)))
    return c,bad
for n in range(int(sys.argv[1]),int(sys.argv[2])+1): print(n,"lines (both roles of the sides)",*run(n),"= bad",flush=True)
