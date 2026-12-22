# one arm each: brute force of the rotation argument. For sizes a,b: least f (and h) over all f,h with a*f=b*h for which g disjoint cycles avoid 0,f,-h
from math import gcd
for a in range(1,13):
    for b in range(1,13):
        g=gcd(a,b);ok=[]
        for e in range(1,3*g+3):
            f,h=e*b//g,e*a//g;seen=set();good=0
            for x in range(-h+1,f):
                if x in seen:continue
                c=[];y=x
                while y not in seen:
                    seen.add(y);c.append(y);y=y+f if y<0 else y-h
                    if not -h<=y<=f:break
                    if y==0 and x!=0:pass
                if all(t not in (0,f,-h) for t in c) and len(c)==(a+b)//g:good+=1
            if good>=g:ok.append((f-1-b,h-1-a))
        assert min(ok)==(b//g-1,a//g-1),(a,b,ok[:3])
print('least K1,K2 = b/g-1, a/g-1 for all a,b up to 12')
