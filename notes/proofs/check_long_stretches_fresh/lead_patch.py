"""Own lead: row 5.1 with c pendant leaves at the branch node. Makes lead_tree.py text from tree.py and runs it."""
import sys,os
from rows import *
if len(sys.argv)==1:
    n=0
    for k in(3,4,5):
        w=3**k;q=(w-1)//2;p1=P(k);lim=(3**(k-2)-1)//2
        for a in range(0,2*lim+1,2):
            for b in range(0,3**(k-2),1 if k<5 else 5):
                for c in(1,2,7,w,3*w+1):
                    g={q+s*d for d in range(1,a//2+1) for s in(1,-1)}
                    e1=[(q,i) for i in range(c)]+[(q if p in g else p,c+p1[p]) for p in range(w)]+[(q,c+w+i) for i in range(b)]
                    e2=[(p,p1[p-b-c]) for p in range(b+c,w+b+c)]
                    assert sums(e1)==list(range(q,3*q+b+c+1)) and sorted(y for _,y in e1)==list(range(w+b+c)) and sums(e2)==list(range(q+b+c,3*q+b+c+1)); n+=1
    print("row 5.1 with pendant leaves:",n,"rows right"); sys.exit()
t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tree.py')).read()
def rep(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
rep("s53=((N-4*q*(q+1)-Sb)","pend={v:random.choice([0,1,5,w,5*w]) for v in singles}; pl=[]; N0=N; N+=sum(pend.values())\ns53=((N0-4*q*(q+1)-Sb)")
rep("        put(ed[0]); lab[v]=(sd,start+q)\n","        c=pend[v]\n        if c: ed=[[(q,i) for i in range(c)]+[(x,c+y) for x,y in ed[0]],[(p,P1[p-b-c]) for p in range(b+c,w+b+c)]]\n        put(ed[0]); lab[v]=(sd,start+q); pl.extend((v,(sd^1,other+i)) for i in range(c))\n")
rep("leaf(l,st[P1i[i]],t+1,(sd^1,other+i))","leaf(l,st[P1i[i]],t+1,(sd^1,other+c+i))")
rep("nx=[None]*(w+b)\n","nx=[None]*(w+b+c)\n")
rep("        for p,n in mp.items(): nx[p]=n\n        if b==0:","        for p,n in mp.items(): nx[p]=n\n        if c: nx=[None]*c+nx[:w+b]\n        if b+c==0:")
rep("[start+w+c for _,c in ed[1]])\n            s2=[None]*w\n            for a,c in ed[1]: s2[c]=nx[a]\n            st=s2; start,other=start+w,other+w+b; t+=2; F+=2*w+b","[start+w+y for _,y in ed[1]])\n            s2=[None]*w\n            for a,y in ed[1]: s2[y]=nx[a]\n            st=s2; start,other=start+w,other+w+b+c; t+=2; F+=2*w+b+c")
rep("return f,beg,(2 if b else 1)","return f,beg,(2 if b+pend[r[1]] else 1)")
rep("f[p]=P1[P1[p]-b] if b else P1[p]","f[p]=P1[P1[p]-b] if b+pend[r[1]] else P1[p]")
rep("beg=[(P1[P1[p]-b] if b else P1[p])","beg=[(P1[P1[p]-b] if b+pend[r[1]] else P1[p])")
rep('{N} {m}\\n")','{N} {m+len(pl)}\\n")\n    for v,(s_,x_) in pl: f.write(f"{lab[v][1] if lab[v][0]==0 else N-lab[v][1]} {x_ if s_==0 else N-x_} 1\\n")')
rep('print(f"built seed','print(f"pendant leaves added {sorted(pend.values())}: built seed')
exec(compile(t,'lead_tree','exec'))
