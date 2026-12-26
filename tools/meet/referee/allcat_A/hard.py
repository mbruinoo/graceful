"""Adversarial words for witness (mode words): long bare runs, runs at the ends, one leaf only. hard.py n count seed"""
import sys,random
n,c,seed=map(int,sys.argv[1:4]); r=random.Random(seed); m=n-2; W=set()
W.add('0'*m)                                             # path
for k in (0,1,2,3,(m-2)//2,(m-2)//3): W.add('0'*k+'1'+'0'*(m-2-k))   # one leaf
def fill(m,p):
    s=''
    while m:
        if m>1 and r.random()<p: s+='1'; m-=2
        else: s+='0'; m-=1
    return s
while len(W)<c:
    t=r.randrange(5)
    if t==0: a=r.randrange(m//2,m-3); W.add('0'*a+fill(m-a,r.choice([.3,.6,1])))          # long tail
    elif t==1: a=r.randrange(2,m//2-1); b=r.randrange(2,m//2-1); W.add('0'*a+fill(m-a-b,.8)+'0'*b)
    elif t==2: a=r.randrange(m//3,m-6); x=r.randrange(2,m-a-2); W.add(fill(x,.9)+'0'*a+fill(m-a-x,.9))
    elif t==3: k=r.randrange(2,5); s=['0']*(m-k); [s.__setitem__(i,'1') for i in r.sample(range(m-k),k)]; W.add(''.join(s))
    else: s=['1']*(m//2); s=''.join(s)+('0' if m%2 else ''); k=r.randrange(1,4); i=r.randrange(len(s)); s=s[:i]+s[i+k:]; s=s[:r.randrange(len(s)+1)]; W.add(s+'0'*(m-len(s)-s.count('1')))
print('\n'.join(sorted(W)))
