# F under mu: 1^a 0 1^b, b even, p=1, q=a+1 >= mu(n), n from 108. Which of the two moves applies?
mu=lambda n:8*n//25-3 if n>=28 else 4
lam=lambda n:7*(n//24)-3
old=new=tot=0;bad=[]
for n in range(109,4001,2):
    for b in range(2,(n-1)//2,2):
        a=(n-1)//2-b;q=a+1
        if q<mu(n):continue
        tot+=1
        # move 1: y = 1^(29-b) 0 1^b (59 nodes) general demand, last on 30-b
        m1l=b<=28 and 30-b>=lam(59); m1m=b<=28 and 30-b>=mu(59)
        # move 2: x=1^(a-1), y=1 0 1^b with last on 2, families at lam-1
        nx,ny=2*a-2,2*b+3
        m2=nx>=24 and ny>=24 and q-2-(lam(nx)-1)-(lam(ny)-1)>=2
        if not((b<=18 and m1m) or m2):bad.append((n,a,b,q))
        if b<=18 and not m1m and m1l:old+=1
print('demands',tot,'neither move:',len(bad),bad[:3],'; b<=18 but place below mu(59):',old, 'mu(59)=',mu(59))
