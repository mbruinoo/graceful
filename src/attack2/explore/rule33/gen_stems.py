# gen_stems.py K A M ... -> tree line in the vertex order of f33sat.py 'stems K A M'
import sys, os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','f33sat'))
def stems(K,A,M):
    E=[]; n=1
    for _ in range(K):
        p=0
        for _ in range(A): E.append((p,n)); p=n; n+=1
        for _ in range(M): E.append((p,n)); n+=1
    return E
if __name__=='__main__':
    a=list(map(int,sys.argv[1:]))
    for i in range(0,len(a),3): print(' '.join('%d %d'%e for e in stems(*a[i:i+3])))
