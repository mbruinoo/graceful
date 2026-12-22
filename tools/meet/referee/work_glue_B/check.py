# check.py : reads lines "... code labels" (last two fields); re-checks from scratch, straight from the definition, that the root is on slot 0, that the
# line is graceful, and that every leaf class other than the root has a member coming off alone or in a true pair.
import sys
from itertools import combinations
def parse(s):
    P=[];st=[]
    for c in s:
        if c=='(':P.append(st[-1] if st else -1);st.append(len(P)-1)
        else:st.pop()
    return P
def graceful(P,lab,S=()):
    keep=sorted(lab[v] for v in range(len(P)) if v not in S);pos={x:i for i,x in enumerate(keep)}
    return sorted(abs(pos[lab[v]]-pos[lab[P[v]]]) for v in range(1,len(P)) if v not in S)==list(range(1,len(keep)))
def classes(P):
    n=len(P);C=[[] for _ in P]
    for v in range(1,n):C[P[v]].append(v)
    code=['']*n
    for v in range(n-1,-1,-1):code[v]='('+''.join(sorted(code[u] for u in C[v]))+')'
    key=[()]*n
    for v in range(1,n):key[v]=key[P[v]]+(code[v],)
    return {v:key[v] for v in range(1,n) if not C[v]}
def isP(P,lab):
    if lab[0]!=0 or sorted(lab)!=list(range(len(P))) or not graceful(P,lab):return False
    K=classes(P);one={v for v in K if graceful(P,lab,(v,))};sv={K[v] for v in one}
    for x,y in combinations([v for v in K if v not in one],2):
        if not(K[x] in sv and K[y] in sv) and graceful(P,lab,(x,y)):sv|={K[x],K[y]}
    return sv==set(K.values())
if __name__=='__main__':
    ok=bad=non=0
    for l in sys.stdin:
        q=l.split()
        if q[-1]=='-':non+=1;continue
        P=parse(q[-2] if q[-2][0]=='(' else q[-7])
        if isP(P,list(map(int,q[-1].split(',')))):ok+=1
        else:bad+=1;print('BAD',l)
    print('good',ok,'bad',bad,'without a line',non)
