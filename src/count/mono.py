# does a new leaf at q lower I_p ?  python3 mono.py n  (T' on n nodes, T'+q on n+1)
import sys
from collections import defaultdict
from math import factorial
def parse(s):
    st=[];
    for c in s:
        if c in '([': st.append([c=='[',[]])
        else:
            x=st.pop()
            if st: st[-1][1].append(x)
            else: return x
def enc(x): return ('[' if x[0] else '(')+''.join(sorted(enc(c) for c in x[1]))+(']' if x[0] else ')')
def nodes(x,par=None,top=None,d=0):
    yield x,par,d
    for c in x[1]: yield from nodes(c,x,None,d+1)
def stab(x): # automorphisms fixing the mark
    from collections import Counter
    r=1
    for c in x[1]: r*=stab(c)
    for m in Counter(enc(c) for c in x[1]).values(): r*=factorial(m)
    return r
def main(n):
    I={}
    for m in (n,n+1):
        for l in open('out/r%d'%m):
            t=l.split(); I[t[6]]=(int(t[13]),int(t[2]),int(t[4]),int(t[7]))
    tot=defaultdict(int);bad=defaultdict(int);ex=defaultdict(list);badl=defaultdict(int)
    for s,(i,dv,L,dep) in I.items():
        if len(s)!=2*n or dep==0: continue
        x=parse(s); st0=stab(x); seen=set()
        for q,par,d in list(nodes(x)):
            kind='v' if d==0 else ('p' if q[0] else ('leaf' if not q[1] else ('twin' if any(not c[1] for c in q[1]) else 'inner')))
            q[1].append([False,[]]); t=enc(q) and enc(x)
            if (t,kind) not in seen:
                seen.add((t,kind))
                j=I.get(t,(0,0,0,0))[0]; k=(kind,min(dv,4)); tot[k]+=1
                if j<i: bad[k]+=1; ex[k].append((i-j,i,j,s,t))
                if j*stab(x)<i*st0: badl[k]+=1
            q[1].pop()
    for k in sorted(tot): print(n,k,'cases',tot[k],'I drops',bad[k],'labelled drops',badl[k],sorted(ex[k],key=lambda e:e[2]/e[1])[:3])
if __name__=="__main__": main(int(sys.argv[1]))
