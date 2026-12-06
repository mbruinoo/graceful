import itertools,sys
from collections import Counter
def Fkey(p,q): return tuple(sorted(list(range(1,2*q,2))+list(range(2,2*p+1,2))))
def absv(tau,marks,n):
    return tuple(sorted(abs((tau[x]-(x+1)) if marks[x]=='D' else 2*n+1-tau[x]-(x+1)) for x in range(n)))  # tau 1-based values, x 0-based
designs={}
NMAX=int(sys.argv[1])
for n in range(1,NMAX+1):
    for tau in itertools.permutations(range(1,n+1)):
        for marks in itertools.product('DA',repeat=n):
            k=absv(tau,marks,n)
            designs.setdefault(k,[]).append((tau,marks))
found=Counter(); samples={}
tested=0
for n in range(1,NMAX):
    for p in range(0,n+1):
        q=n-p
        if q<0: continue
        D=designs.get(Fkey(p,q),[])
        for t in (1,2,3):
            if n+t>NMAX: continue
            for (tau,marks) in D:
                for c in range(n+1):          # position cut: new positions c+1..c+t
                    for cv in range(n+1):     # value cut: new values cv+1..cv+t
                        for newv in itertools.permutations(range(1,t+1)):
                            for nm in itertools.product('DA',repeat=t):
                                N=n+t
                                T=[0]*N;M=['']*N
                                for x in range(n):
                                    xx=x+1 if x<c else x+1+t
                                    T[xx-1]=tau[x] if tau[x]<=cv else tau[x]+t
                                    M[xx-1]=marks[x]
                                for i in range(t):
                                    T[c+i]=cv+newv[i]; M[c+i]=nm[i]
                                tested+=1
                                if absv(T,M,N)==Fkey(p,q+t):
                                    found[(p,q,t,c==cv)]+=1
                                    samples.setdefault((p,q,t),(tau,marks,c,cv,T,M))
print('tested',tested)
print('successful insertions (p,q,t,c==cv):',dict(found))
for k,v in list(samples.items())[:5]: print(k,v)
print('--- explicit p>0, c==cv examples')
shown=0
for n in range(1,NMAX):
  for p in range(1,n+1):
    q=n-p
    for (tau,marks) in designs.get(Fkey(p,q),[]):
        t=1
        for c in range(n+1):
            for newv in itertools.permutations(range(1,t+1)):
              for nm in itertools.product('DA',repeat=t):
                N=n+t;T=[0]*N;M=['']*N
                for x in range(n):
                    xx=x+1 if x<c else x+1+t
                    T[xx-1]=tau[x] if tau[x]<=c else tau[x]+t; M[xx-1]=marks[x]
                for i in range(t): T[c+i]=c+newv[i]; M[c+i]=nm[i]
                if absv(T,M,N)==Fkey(p,q+t) and shown<4 and p<=2:
                    shown+=1;print('F(%d,%d)->F(%d,%d) cut %d: tau=%s marks=%s -> tau=%s marks=%s'%(p,q,p,q+t,c,tau,''.join(marks),tuple(T),''.join(M)))
