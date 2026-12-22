# big.py killers NMAX | asym N K COUNT SEED | long : larger attack trees, every root class of largest degree
import sys,random,subprocess,os
from cover import enc
from fam import tree,leg,star
sys.setrecursionlimit(9999)
def roots(E,n):
    A=[[] for _ in range(n)]
    for a,b in E:A[a].append(b);A[b].append(a)
    D=max(map(len,A));return {enc(A,x) for x in range(n) if len(A[x])==D},A
f=sys.argv[1]
if f=='killers':
    s=set();here=os.path.dirname(os.path.abspath(__file__))
    for l in subprocess.run([sys.executable,here+'/../../../../src/mine/universal.py','70'],capture_output=True,text=True).stdout.splitlines():
        k,n,t=l.split('\t');n=int(n);E=[tuple(map(int,e.split('-'))) for e in t.split()]
        if n<=int(sys.argv[2]):
            s|=roots(E,n)[0]
            for v in(0,n-1):                        # src/bigpar: two spares on the middle dot, on the last dot
                if n+2<=int(sys.argv[2]):s|=roots(E+[(v,n),(v,n+1)],n+2)[0]
    print('\n'.join(sorted(s,key=len)))
if f=='asym':      # random trees of largest degree 3 or 4 with no symmetry at all and at least K leaves: every leaf is a class of its own
    n,K,c,seed=map(int,sys.argv[2:]);R=random.Random(seed);s=set()
    while len(s)<c:
        D=R.choice((3,4));E=[];d=[0]*n
        for i in range(1,n):
            p=R.choice([x for x in range(i) if d[x]<D]);E.append((p,i));d[p]+=1;d[i]+=1
        if d.count(1)<K:continue
        r,A=roots(E,n)
        if len({enc(A,x) for x in range(n)})==n:s.add(sorted(r)[R.randrange(len(r))])
    print('\n'.join(sorted(s)))
if f=='long':      # long equal legs, with and without spares
    for k in (3,4,5):
        for L in range(4,14):
            for sp in (0,1,2):
                for x in (0,L-1,L+1):
                    t=tree(*[leg(1)]*sp,*[leg(L)]*k,*([leg(x)] if x else []))
                    if 26<t.count('(')<=44:print(t)
