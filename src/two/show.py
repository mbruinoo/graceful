import sys
from collections import defaultdict
def legs(line):
    x=line.split()[1:];M,t,q,a=map(int,x[:4]);adj=defaultdict(list)
    for z in x[4:]:
        L,p=map(int,z.split(':'))
        if p: adj[p].append(p+L);adj[p+L].append(p)
    R=[]
    for s in (M-t,q-t):
        w=[s];pr=None
        while 1:
            n=[u for u in adj[w[-1]] if u!=pr]
            if not n: break
            pr=w[-1];w.append(n[0])
        R.append(w)
    return M,t,q,a,R
def ok(M,t,R):
    A,B=R;E=[A[0]+t,B[0]+t]+[abs(x-y) for w in R for x,y in zip(w,w[1:])]
    return sorted(A+B)==list(range(1,M+1)) and sorted(E)==list(range(1,M+1))
if __name__=='__main__':
    for line in sys.stdin:
        if line.startswith('ARCS'):
            M,t,q,a,R=legs(line);print('M',M,'t',t,'q',q,'a',a,len(R[0]),ok(M,t,R))
            for w in R: print('   slots ',*w);print('   length',*[abs(x-y) for x,y in zip(w,w[1:])])
        else: print(line.strip()[:60],line.count('#'))
