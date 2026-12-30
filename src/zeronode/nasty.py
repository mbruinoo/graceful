"""Structured trees: a centre with groups of equal branches, some direct and some through a stem; regular trees; spiders. n between 15 and 40."""
from itertools import product
L='()'
star=lambda k:'('+L*k+')'; stem=lambda s,m:'('*m+s+')'*m
B=[star(k) for k in range(1,6)]+[stem(star(k),1) for k in (0,1,2,3,4)]+[stem(star(k),2) for k in (0,2,3)]+['('+star(2)*2+')','('+star(1)*2+')','('+star(3)*2+')','('+star(1)*3+')','('+star(2)+L+')']
out=set()
for x,y in product(B,B):
    for i in range(1,8):
        for j in range(0,4):
            t='('+x*i+y*j+')'; n=len(t)//2
            if 15<=n<=40: out.add(t)
for t in sorted(out,key=lambda t:(len(t),t)):
    st=[];p=[];c=0
    for ch in t:
        if ch=='(':
            if st: p.append(st[-1])
            st.append(c); c+=1
        else: st.pop()
    print(c,*p)
