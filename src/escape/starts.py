"""Lines with a throat to hang the growing leg on (SAT, each checked).
starts.py path B1 B2   : for b = B1..B2 the least a1 such that the path a1,b has a line with a throat, v on slot 0 and the end of leg a1 at depth 1, 2 or 3
starts.py spider S     : legs b >= c, b+c <= S: is there a line with a throat, v on slot 0 (then a third leg grows on v, depth = nodes on v's side - 1)"""
import sys
sys.argv=[sys.argv[0]]+sys.argv[1:]
A=sys.argv[1:];sys.argv=['hard.py','5','20'];sys.stdin=open('/dev/null')
from hard import alpha
def legs(*L):
    par=[-1]
    for l in L:
        q=0
        for _ in range(l): par.append(q);q=len(par)-1
    return par
def ok(L,par,p):
    n=len(par);return sorted(L.values())==list(range(n)) and L[0]==0 and sorted(abs(L[i]-L[par[i]]) for i in range(1,n))==list(range(1,n)) and all((L[i]<p)!=(L[par[i]]<p) for i in range(1,n))
if A[0]=='path':
    for b in range(int(A[1]),int(A[2])+1):
        for a in range(1,3*b+6):
            par=legs(a,b);r=alpha(list(range(a+b+1)),par,a,[1,2,3])
            if r and r!='?':
                L,p,_=r;assert ok(L,par,p);w=L[a];t=p-1-w if w<p else w-p
                print(f"b={b}: a1={a} depth {t} :",*[L[i] for i in range(1,a+1)],'|',*[L[i] for i in range(a+1,a+b+1)],flush=True);break
            if r=='?': print(f"b={b} a1={a} open",flush=True)
else:
    S=int(A[1]);bad=[];op=[];good=0
    for b in range(1,S):
        for c in range(1,min(b,S-b)+1):
            par=legs(b,c);r=alpha(list(range(b+c+1)),par,0,range(b+c+1))
            if r is None: bad.append((b,c))
            elif r=='?': op.append((b,c))
            else: assert ok(r[0],par,r[1]);good+=1
    print('legs b,c with b+c <=',S,': line with a throat and v on 0 for',good,'| none for',bad,'| open',op)
