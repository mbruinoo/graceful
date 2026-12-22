# small.py: (1) tests the lines of src/hub/more2.txt and the two worked examples of WRITEUP section 2 from the definition; (2) smallest trees of the general k-arm condition
import re,itertools,os
H=os.path.dirname(os.path.abspath(__file__))+'/../../../../src/hub/'
def edges(w,names=False):
    E=[];n=0;p=None
    for c in w:
        me=n;n+=1
        if p is not None:E.append((p,me))
        for _ in range(int(c)):E.append((me,n));n+=1
        p=me
    return n,E
bad=0;k=0
for l in open(H+'more2.txt'):
    a,b=l.split('|');w,s=a.split();p=list(map(int,b.split()));n,E=edges(w);k+=1
    ok=sorted(p)==list(range(n)) and sorted(abs(p[a]-p[b]) for a,b in E)==list(range(1,n)) and p[0]==int(s)
    ok&=any(all(min(p[a],p[b])<g<max(p[a],p[b])+0.0 for a,b in E) for g in [i+.5 for i in range(n)])
    bad+=not ok
print('more2 lines',k,'bad',bad)
T="a2 v b2 c2 c4 d4 d2 d1 d2' d3 d4' c3 c1 c2' b3 b2' b1 a1 a3 a2'".split()
E=[('v',a+'1') for a in 'abcd']+[(a+str(i),a+str(i+1)) for a,m in zip('abcd',(3,3,4,4)) for i in range(1,m)]+[(x,x+"'") for x in ('a2','b2','c2','d2','d4')]
X="x5 x3 x2' x1 x9 x8' x12' x11 x6' x7 x6 x12 x8 x10 x2 x4".split()
F=[('x%d'%i,'x%d'%(i+1)) for i in range(1,12)]+[(x,x+"'") for x in ('x2','x6','x8','x12')]
for o,e in ((T,E),(X,F)):print('example',len(o),sorted(abs(o.index(a)-o.index(b)) for a,b in e)==list(range(1,len(o))),len(set(o))==len(o))
# arms that start with a bare node: s spine nodes, c=s//2 at even distance, o=s-c+leaves, 0<=leaves<=2c, at least 11 nodes
A=sorted({(s-s//2+l,s//2) for s in range(1,40) for l in range(2*(s//2)+1) if 11<=s+l<=60},key=sum)
for K in range(2,8):
    n1=min((o+c for o,c in A if c>K));st={0:(0,())}      # sum of c so far -> (nodes, arms)
    for j in range(2,K+1):
        ns={}
        for q,(m,r) in st.items():
            for o,c in A:
                if K+2+q<=(o if j<K else o+c):
                    z=(m+o+c,r+((o,c),))
                    if q+c not in ns or z<ns[q+c]:ns[q+c]=z
        st=ns
    z=min(st.values());print('k =',K,'smallest tree of the general condition:',1+n1+z[0],'nodes; arms (o,c):',z[1])
