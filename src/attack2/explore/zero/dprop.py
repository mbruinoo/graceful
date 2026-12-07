# Proposition 5 (REPORT.md): D(a,1) + k legs of length 2 at the centre w is graceful for every a >= 1, k >= 1.
# Labelling of D(a,1): c1 = 0 with leaves 4..m, c2 = 1 with leaf 2, w = 3 (m = a+3).  Cut p = 2 (Theorem P, e = 1, d = 2):
# shift labels >= 2 up by 2k, pair the gap cells 2..2k+1 as (2+i, 2k+1-i), join to w the cell at even distance, the other to it.
import sys
def build(a,k):
    m=a+3; W=2*k; sh=lambda x: x+W if x>=2 else x
    E=[(sh(3),0),(sh(3),1),(1,sh(2))]+[(0,sh(x)) for x in range(4,m+1)]
    u=sh(3)
    for i in range(k):
        s,t=2+i,2*k+1-i
        near,far=(s,t) if (u-s)%2==0 else (t,s)
        E+=[(u,near),(near,far)]
    return m+W,E
bad=0; cnt=0
for a in range(1,int(sys.argv[1])+1):
    for k in range(1,int(sys.argv[2])+1):
        M,E=build(a,k); labs=sorted({x for e in E for x in e}); lens=sorted(abs(x-y) for x,y in E)
        cnt+=1; bad+= not (labs==list(range(M+1)) and lens==list(range(1,M+1)) and len(E)==M)
print(f"a <= {sys.argv[1]}, k <= {sys.argv[2]}: {cnt} labellings, failures {bad}")
print("example a=2, k=1:", build(2,1))
