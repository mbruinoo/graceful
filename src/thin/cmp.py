# cmp.py N: ends.cpp (with and without pruning, with TIPS=1) against fam32's counts, all trees on N dots, all classes of root: sum over outer brackets at the root
import sys,subprocess,os
from allroots import rows
n=int(sys.argv[1]); T=[l.strip() for l in open(f'out/trees{n}.txt') if l.strip()]
tab={tuple(l.split()[:2]):int(l.split()[6]) for l in open(f'out/a{n}.tab')}
for ev in ({'TIPS':'1'},{'TIPS':'1','NOPRUNE':'1'}):
    out=subprocess.run(['./ends'],input='\n'.join(T),text=True,capture_output=True,env=dict(os.environ,**ev)).stdout
    D={}
    for l in out.split('\n'):
        if l: i,e,c=l.split()[:3]; D.setdefault(int(i),[]).append((e,int(c)))
    bad=0;tot=0
    for i,s in enumerate(T):
        E=[tuple(map(int,e.split('-'))) for e in s.split()];A=[[] for _ in range(n)]
        for a,b in E:A[a].append(b);A[b].append(a)
        def enc(x,p): return '('+''.join(sorted(enc(y,x) for y in A[x] if y!=p))+')'
        cnt={}
        for e,c in D[i]:
            a,b=map(int,e.split('-'));cnt[tuple(sorted((enc(a,b),enc(b,a))))]=c
        for k,x,*_ in rows(A):
            # directed classes of brackets at x
            keys={(enc(x,y),enc(y,x)) for y in A[x]}
            s_=sum(cnt[tuple(sorted(q))] for q in keys); tot+=1; bad+= s_!=tab[(str(i),str(x))]
    print(n,ev,'roots',tot,'different',bad)
