"""Edges between two non-leaf nodes only. python3 nonleaf.py DIR sizes... : exhaustive files q{n}.a*.o, sampled files nl{n}"""
import sys,glob,os
S=sys.argv[1]; ns=list(map(int,sys.argv[2:])); src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'edges.py')).read().split('for n in range(4')[0]; sys.argv=['x',S,'4']; exec(src)
law=lambda k,n: n%2==0 and even(k[0])+even(k[1])==2 and all(len(ch(z[1:-1]))%2==1 for z in k)
def diam(k):
    a,_=adj(k)
    def far(s):
        d={s:0}; q=[s]
        for v in q:
            for w in a[v]:
                if w not in d: d[w]=d[v]+1; q.append(w)
        return q[-1],d[q[-1]]
    return far(far(0)[0])[1]
print('n | non-leaf edges | no | parity law | two stars | star and two legs of 2 | anything else | largest diameter among the middle two | parity law contradicted')
for n in ns:
    E={}
    if os.path.exists(f'{S}/nl{n}'):
        for l in open(f'{S}/nl{n}'):
            p=l.split()
            if len(p)==3: E[tuple(sorted(p[:2]))]=int(p[2])
    else:
        for f in glob.glob(f'{S}/q{n}.a*.o'):
            for l in open(f):
                b=[x.split(':') for x in l.split()[1:]]
                for i,x in enumerate(b): E[tuple(sorted(('('+''.join(sorted(y[1] for j,y in enumerate(b) if j!=i))+')',x[1])))]=int(x[2])
        E={k:o for k,o in E.items() if '()' not in k}
    bad=[k for k in E if not E[k]]; P=[k for k in bad if law(k,n)]; R=[k for k in bad if not law(k,n)]; A=[k for k in R if kind(k)[0]=='A']; C=[k for k in R if kind(k)[0]=='C']; X=[k for k in R if kind(k)[0] not in 'AC']
    print(n,len(E),len(bad),len(P),len(A),len(C),len(X),max(map(diam,A+C),default='-'),sum(E[k] for k in E if law(k,n)),sep=' | ')
    for k in X[:6]: print('     ?',*k)
