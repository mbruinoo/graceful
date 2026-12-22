# W3 on large trees: T with deg v = 3 (or d), v not of largest degree as a rule: find a leaf y not on v and a line in which y comes off alone.
# python3 wsat.py seed count nmin nmax d sec
import sys,random; from mono import parse,enc,nodes; from sat import solve
seed,cnt,a,b,d=map(int,sys.argv[1:6]); sec=float(sys.argv[6]); R=random.Random(seed)
for _ in range(cnt):
    n=R.randint(a,b); v=[False,[]]; al=[]; kind=R.choice(sys.argv[7].split(',') if len(sys.argv)>7 else ['hub1','hub2','hub3','free'])
    core=n-1 if kind=='free' else max(d+1,int(n*R.uniform(.15,.4)))
    for i in range(core):
        q=v if i<d else R.choice(al); x=[False,[]]; q[1].append(x); al.append(x)
    if kind!='free':
        H=R.sample(al,min(len(al),int(kind[3]))); w=[R.random()+.1 for _ in H]
        for i in range(n-1-core): R.choices(H,w)[0][1].append([False,[]])
    T=enc(v); par=[(len(q[1]),q) for q in al if any(not c[1] for c in q[1])]; par.sort(key=lambda t:-t[0]); res='?'
    for k,q in par[:4]:
        i=[j for j,c in enumerate(q[1]) if not c[1]][0]; y=q[1].pop(i); q[0]=True; N,r,line=solve(enc(v),sec); q[0]=False; q[1].append(y)
        if r=='YES': res='YES'; break
    print(n,kind,res,T,flush=True)
