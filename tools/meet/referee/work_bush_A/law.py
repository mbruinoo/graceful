"""Referee A: the depth law on every throat line of every tree (own enumeration: lengths longest first), and on random large
throat lines (random ring stacks: each new bracket length l downwards joins a placed node to a new slot next to the throat)."""
import random
def allines(n):
    c=0;E=[]
    def rec(l,lo,hi,comp):
        nonlocal c
        if l==0:
            c+=1;dg=[0]*n
            for a,b in E:dg[a]+=1;dg[b]+=1
            p=hi                                 # slots below hi are low; lo<hi, and hi-lo==1 because of length 1
            assert hi-lo==1
            d=[p-x if x<p else x-p+1 for x in range(n)];D=p-(n-p)
            assert 2*sum((2-dg[x])*d[x] for x in range(n))==n+2+D*D;return
        for i in range(n-l):
            j=i+l;L=max(lo,i);H=min(hi,j)
            if L<H and comp[i]!=comp[j]:
                E.append((i,j));rec(l-1,L,H,[comp[i] if z==comp[j] else z for z in comp]);E.pop()
    rec(n-1,0,n-1,list(range(n)));return c
for n in range(2,11):print(n,allines(n),'throat lines, 0 wrong')
# large: caterpillar-type lines and gluings are throat lines; build by throat insertion at any legal place with depth 0, then mirror
random.seed(1)
for _ in range(2000):
    n=random.randint(2,400);lo,hi=0,n-1;E=[(0,n-1)]
    while hi-lo>1:
        if random.random()<.5:lo+=1
        else:hi-=1
        E.append((lo,hi))
    dg=[0]*n
    for a,b in E:dg[a]+=1;dg[b]+=1
    p=hi;D=2*p-n
    assert 2*sum((2-dg[x])*(p-x if x<p else x-p+1) for x in range(n))==n+2+D*D
print('2000 large lines to 400 nodes, 0 wrong')
