# Coordinator's own check of the centre-at-0 families (written without reading families.py / check.py).
# Tree: centre 0 - mid - hub - leaves.  Growth placement <=> labels 0..m once, lengths 1..m once,
# lengths strictly decrease away from the centre (README Theorem 7).
def ok(J,M,stems):
    m=J*(M+2); labs=[0]; lens=[]
    for mid,hub,leaves in stems:
        if len(leaves)!=M: return False
        labs+= [mid,hub]+list(leaves)
        a=mid; b=abs(mid-hub); lens+=[a,b]
        if not a>b: return False
        for l in leaves:
            c=abs(l-hub); lens.append(c)
            if not b>c: return False
    return sorted(labs)==list(range(m+1)) and sorted(lens)==list(range(1,m+1))
def skolem(J,M,seq):  # seq: list of (a,b,mark) with b-a=i for i=1..J
    out=[]
    for i,(a,b,mk) in enumerate(seq,1):
        assert b-a==i
        v=b if mk=='L' else b+i; hub=a if mk=='L' else b; first=b if mk=='L' else a
        out.append((J*M+v,hub,[first]+[v+J*t for t in range(1,M)]))
    return out
def R(c,J,lo,hi): return [J*t+c for t in range(lo,hi+1)]
def h6(M): m=6*M+12; return [(m,5,[1]+R(9,6,1,M-1)),(m-1,7,R(7,6,1,M)),(m-2,8,R(4,6,1,M)),(m-3,4,R(5,6,1,M)),(m-4,9,[6]+R(8,6,1,M-1)),(m-6,3,[2]+R(6,6,1,M-1))]
def h7(M): m=7*M+14; return [(m,10,R(6,7,1,M)),(m-1,11,[12]+R(3,7,2,M)),(m-2,7,R(8,7,1,M)),(m-3,5,[3]+R(7,7,1,M-1)),(m-4,2,R(2,7,1,M)),(m-5,6,[1]+R(4,7,2,M)),(m-7,8,[4]+R(5,7,2,M))]
def h3(M): m=3*M+6; return [(m,2,R(7,3,0,M-1)),(m-1,4,R(5,3,0,M-1)),(m-3,3,[1]+R(6,3,0,M-2))]
S4=[(7,8,'L'),(3,5,'L'),(1,4,'U'),(2,6,'L')]
if __name__=="__main__":
    N=300
    print("skolem4",all(ok(4,M,skolem(4,M,S4)) for M in range(1,N+1)))
    print("h3",all(ok(3,M,h3(M)) for M in range(1,N+1)))
    print("h6",all(ok(6,M,h6(M)) for M in range(1,N+1)))
    print("h7",all(ok(7,M,h7(M)) for M in range(1,N+1)))
