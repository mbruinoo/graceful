# starts_in.py nmax : inputs for starts.cpp: v with bare legs A, l leaves, a path of m nodes to q.
import sys
def tree(A,m,l):
    P=[];n=1;tips=[]
    for i,k in enumerate((m,)+A):
        p=0
        for _ in range(k): P.append(p); p=n; n+=1
        if i: tips.append(p)
        else: q=p
    P+=[0]*l
    return P,q,tips
if __name__=='__main__':
    N=int(sys.argv[1]); sets=[(a,) for a in range(2,11)]+[(3,3),(5,3),(7,3)]
    for l in (0,1,2):
        for A in sets:
            for m in range(1,14):
                P,q,t=tree(A,m,l)
                if len(P)+1<=N: print('A',*A,'l',l,'m',m,'|',*P,'|',q,'|',*t)
