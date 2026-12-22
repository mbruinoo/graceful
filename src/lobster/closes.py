# Does the ring table serve every word?  closes.py FILE NLETTERS R [allowed-follow]  : subset automaton over (depth sets of the last R cuts).
# State: tuple of (letters since the cut, depth set at the cut) for the last R cuts. A word is served when the set at its end is not empty.
import sys
from collections import defaultdict,deque
def load(fn):
    T=defaultdict(set)
    for l in open(fn):
        a=l.split(':')[0].split(); T[tuple(map(int,a[0].split(',')))].add((int(a[1]),int(a[2])))
    return T
def close(T,n,R,cap=200000,bad=None,D=99,ends=None):
    """ends: optional table word->set of s (last pieces). returns (closed?, states, unserved words)"""
    start=(((),'*'),); Q=deque([(start,())]);seen={start};uns=[];dead=[]
    while Q:
        st,w=Q.popleft()
        for a in range(n):
            if bad and bad(w+(a,)):continue
            new=set();fin=False;cuts=[]
            for since,S in st:
                z=since+(a,)
                for s,t in T.get(z,()):
                    if (s==-1 if S=='*' else s in S):
                        if t>=0:new.add(t)
                        else:fin=True
                if len(z)<R:cuts.append((z,S))
            if new:cuts.append(((),frozenset(new)))
            ns=tuple(cuts)
            if not new and not fin:
                uns.append(w+(a,))
            if not cuts or not any(S for _,S in cuts):
                dead.append(w+(a,));continue
            if len(dead)>400:break
            if ns not in seen:
                seen.add(ns);Q.append((ns,w+(a,)))
                if len(seen)>cap:return None,len(seen),uns,dead
    return (not dead),len(seen),uns,dead
if __name__=='__main__':
    T=load(sys.argv[1]);n=int(sys.argv[2]);R=int(sys.argv[3])
    ok,s,u,d=close(T,n,R)
    d.sort(key=len);u.sort(key=len)
    print('rings',sum(map(len,T.values())),'CLOSED' if ok else 'cap' if ok is None else 'open','states',s,'| unserved',len(u),*[''.join(map(str,x)) for x in u[:10]],'| dead',len(d),*[''.join(map(str,x)) for x in d[:14]])
