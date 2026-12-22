"""Weighted depth law on every throat line of every tree: sum over nodes of (2-deg)*(distance to the throat, 1,2,..) = (n+2+D^2)/2, D = low nodes - high nodes."""
import sys
def go(n):
    N=n-1;c=0;p=[0]*n
    def rec(l,lo,hi,uf):
        nonlocal c
        if l==0:
            dg=[0]*n
            for k in range(1,n):dg[p[k]]+=1;dg[p[k]+k]+=1
            L=lo+1;H=n-L;s=sum((2-dg[x])*((L-x) if x<L else x-L+1) for x in range(n));assert 2*s==n+2+(L-H)**2;c+=1;return
        for i in range(N-l+1):
            a=max(lo,i);b=min(hi,i+l)
            if a<b and uf[i]!=uf[i+l]:p[l]=i;q=uf[i];r=uf[i+l];rec(l-1,a,b,[r if z==q else z for z in uf])
    rec(N,0,N,list(range(n)));return c
for n in range(2,int(sys.argv[1])+1):print(n,go(n),'throat lines, 0 wrong')
