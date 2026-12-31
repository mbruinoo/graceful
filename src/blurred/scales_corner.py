"""SCALES.md section 4: the corner behind a sharp start, as a linear program in cells of width 1 (unit: the corner's own scale).
Old numbers t<0 are all used and carry open edges with density at most SIG on each side; numbers t>0 and places z>0 (counted from the corner) are free.
Low and high are treated alike.  K[i,j]: inner edges between new numbers (ends i, j); h[i,j]: old number -i-1/2 to new inner node j; m[i,j]: waiting leaves, parent i, leaf j.
c[j]: share of inner nodes; d[j]: how much their number of inner edges falls short of 2 each (one per component; at most c[j]/10).  From cell R0 on K, m are the strip law of width W.  Maximise the least share mu of leaves in every number and place."""
import sys,numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
SIG=float(sys.argv[1]) if len(sys.argv)>1 else .2
LAM=float(sys.argv[2]) if len(sys.argv)>2 else .1
W=int(sys.argv[3]) if len(sys.argv)>3 else 6
R=int(sys.argv[4]) if len(sys.argv)>4 else 60
I=int(sys.argv[5]) if len(sys.argv)>5 else 40
B=int(sys.argv[6]) if len(sys.argv)>6 else 14
DD=.1;r=LAM/(1-LAM);var={};
def v(k): return var.setdefault(k,len(var))
A=[];b=[];U=[];ub=[]
def eq(t,x): A.append(t);b.append(x)
N=[{} for _ in range(R)];P=[{} for _ in range(2*R+2)];E=[{} for _ in range(R)];Q=[{} for _ in range(R)];S=[{} for _ in range(I)];LN=[{} for _ in range(R)];LP=[{} for _ in range(2*R+2)]
def ad(d,k,x): d[k]=d.get(k,0)+x
mid=lambda i,j:abs(i-j)<=B
# totals are per side: an edge low i - high j and its mirror image have the same weight; places get both
for i in range(R):
    ad(N[i],v(('c',i)),1);ad(E[i],v(('c',i)),-2);ad(E[i],v(('d',i)),1);ad(Q[i],v(('c',i)),-r)
    for j in range(R):
        if not mid(i,j): continue
        k=v(('K',min(i,j),max(i,j)));ad(E[i],k,1)
        for o in(0,1): ad(P[i+j+o],k,.5)
        k=v(('m',i,j));ad(Q[i],k,1);ad(N[j],k,1);ad(LN[j],k,1)
        for o in(0,1): ad(P[i+j+o],k,1);ad(LP[i+j+o],k,1)   # both sides can be the parent's: twice 1/2
for i in range(I):
    for j in range(i,min(R,I)):
        k=v(('h',i,j));ad(S[i],k,1);ad(E[j],k,1)      # old -(i+..), new j: place j-i-1 .. j-i+1
        if j-i-1<0: del S[i][k];del E[j][k];var[('h',i,j)]=k;continue
        for o in(0,1): ad(P[j-i-1+o],k,1)
# units: per side each number 1; a place cell has 1 length per number, edges low-high and high-low (two mirror images) share it: sum over ordered pairs = 1 per place unit, cells of places have width 1
R1=R-B-2;mu=v('mu')
T={}
for k,q in list(var.items()):
    if k[0]=='d': ad(T,q,1);U.append({q:1,v(('c',k[1])):-DD});ub.append(0)
    if k[0]=='h' and k[2]-k[1]-1>=0: ad(T,q,-1)
eq(T,0)   # every open edge that is used brings one more component
for i in range(R1): eq(N[i],1);eq(E[i],0);eq(Q[i],0);U.append({**{k:-x for k,x in LN[i].items()},mu:1});ub.append(0)
for z in range(0,2*R1,2):      # places in cells of width 2 (with width 1 the triangles force an alternating sum, which is an artefact)
    p={};l={mu:2}
    for y in(z,z+1):
        for k,x in P[y].items(): ad(p,k,x)
        for k,x in LP[y].items(): ad(l,k,-x)
    eq(p,2);U.append(l);ub.append(0)
for i in range(I): U.append(S[i]);ub.append(SIG)
bd=[(0,None)]*len(var);tail=R1-2*B-4
g=np.array([max(0,W-abs(k)) for k in range(-B,B+1)],float);g/=g.sum()
for i in range(tail,R):
    bd[var[('d',i)]]=(0,0)
    for j in range(R):
        if mid(i,j) and j>=tail:
            bd[var[('K',min(i,j),max(i,j))]]=(2*(1-LAM)*g[i-j+B],)*2;bd[var[('m',i,j)]]=(LAM*g[i-j+B],)*2
def mat(L): return coo_matrix(([x for d in L for x in d.values()],([i for i,d in enumerate(L) for _ in d],[k for d in L for k in d])),shape=(len(L),len(var))).tocsr()
f=np.zeros(len(var));f[mu]=-1
if 'el' in sys.argv:      # where does it fail: allow misses at cost 1
    nv=len(var);M=len(A)
    for i in range(M): A[i][nv+2*i]=1;A[i][nv+2*i+1]=-1
    var.update({('e',i):nv+i for i in range(2*M)});bd+=[(0,None)]*(2*M);f=np.zeros(len(var));f[nv:]=1
s=linprog(f,A_ub=mat(U),b_ub=ub,A_eq=mat(A),b_eq=b,bounds=bd,method='highs',options={'time_limit':100})
print('stub density %.3f, leaf share %.3f, strip %d, partners within %d, cells %d, old window %d: %s'%(SIG,LAM,W,B,R,I,s.message[:60]),'' if s.x is None else 'least leaf share %.5f, old edges used %.3f per side'%(-s.fun,sum(s.x[k] for q,k in var.items() if q[0]=='h')))

if 'el' in sys.argv and s.x is not None:
    for i in range(M):
        q=s.x[nv+2*i]-s.x[nv+2*i+1]
        if abs(q)>1e-7: print('T' if i==0 else ('N','E','Q')[(i-1)%3]+str((i-1)//3) if i<=3*R1 else 'P%d'%(i-1-3*R1),round(q,4),end='; ')
