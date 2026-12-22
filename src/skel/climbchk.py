# climbchk.py FILE.. : separate check of the lines climb prints: tree equal to the target (by its own canonical text), graceful, v on 0, y comes off alone from p; and the table.
import sys,re
from collections import Counter
def can(ch,u,p): return ('[' if u==p else '(')+''.join(sorted(can(ch,w,p) for w in ch[u]))+(']' if u==p else ')')
for f in sys.argv[1:]:
    ok=no=0; st=Counter(); short=[]
    for l in open(f):
        h,_,fin=l.partition(' # '); w=h.split(); tgt=w[-1]
        if w[1]!='yes': no+=1; short.append((int(w[0]),int(w[2]),tgt)); continue
        ch=[];s=[];p=-1
        for c in tgt:
            if c in '([':
                ch.append([]); 
                if s: ch[s[-1]].append(len(ch)-1)
                if c=='[': p=len(ch)-1
                s.append(len(ch)-1)
            else: s.pop()
        sk,x=fin.strip().split(' |'); par=[];q=[];P=-1
        for c in sk:
            if c in '([':
                par.append(q[-1] if q else -1); q.append(len(par)-1)
                if c=='[': P=len(par)-1
            elif c in ')]': q.pop()
        t=x.split(); X=[int(a.split(':')[0]) for a in t[:-1]]; E=[(X[par[i]],X[i]) for i in range(1,len(X))]+[(X[i],int(b)) for i,a in enumerate(t[:-1]) for b in a.split(':')[1].split(',') if b]; y=int(t[-1])
        def grace(E): return sorted({a for e in E for a in e})==list(range(len(E)+1)) and sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
        assert grace(E+[(X[P],y)]) and X[0]==0; D=[(a-(a>y),b-(b>y)) for a,b in E]; assert grace(D)
        ad={}
        for a,b in E: ad.setdefault(a,[]).append(b); ad.setdefault(b,[]).append(a)
        kids={};stk=[(0,None)]
        while stk:
            a,pa=stk.pop(); kids[a]=[b for b in ad[a] if b!=pa]; stk+=[(b,a) for b in kids[a]]
        sys.setrecursionlimit(9999); assert can(kids,0,X[P])==can(ch,0,p); ok+=1
        n=list(map(int,re.search(r'leaf (\d+) (\d+) (\d+) (\d+) pair (\d+) (\d+) (\d+) (\d+)',h).groups()))
        for i in range(4): st[i]+=n[i]+n[i+4]
        st['pair']+=sum(n[4:])
    print(f,'reached and checked',ok,'not reached',no,'steps with 0,1,2,3 arcs re-placed',[st[i] for i in range(4)],'pairs',st['pair'],'| shortfall',sorted(a-b for a,b,_ in short))
