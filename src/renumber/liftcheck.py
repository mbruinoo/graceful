# the lifting remark of section 6: two lines (here: any two placements) that differ in j brackets, a leaf put in
# the same sorted gap s at slots q, r: the grown ones differ in at most j brackets if q = r, at most j + 1 if not
import random
def ins(P,s,q):
    N=len(P);X=[l for l in P if P[l]<s<=P[l]+l];K=len(X)
    if X and min(X)!=N-K+1: return None
    q2=q+(q>=s);d=N+1-K
    if abs(q2-s)!=d: return None
    R={}
    for l,i in P.items(): a=i+(i>=s);b=i+l+(i+l>=s);R[b-a]=a
    R[d]=min(s,q2);return R
R=random.Random(1);t=[0,0,0]
for _ in range(400000):
    N=R.randrange(4,8);A={l:R.randrange(0,N-l+1) for l in range(1,N+1)};B=dict(A)
    for l in R.sample(range(1,N+1),R.randrange(1,4)): B[l]=R.randrange(0,N-l+1)
    j=sum(A[l]!=B[l] for l in A)
    for s in range(1,N+2):
        X=[(q,x) for q in range(N+1) for x in [ins(A,s,q)] if x];Y=[(q,x) for q in range(N+1) for x in [ins(B,s,q)] if x]
        for q,x in X:
            for r,y in Y:
                g=sum(x[l]!=y[l] for l in x);assert g<=j+(q!=r);t[q!=r]+=1;t[2]+=g==j+1
print("pairs checked: same slot",t[0],"other slot",t[1],"of these one more bracket",t[2])
