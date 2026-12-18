# Check of notes/equal_legs_proof.md: for the equal-leg labelling F(L,r) with zigzag rho (hub 0; leg i, distance j:
# L(i-1)+rho_j for j odd, L(r-i)+rho_j for j even; rho = L,1,L-1,2,...), removing the centre leg i = ceil(r/2)
# removes L consecutive labels, and closing the gap gives exactly F(L,r-1).   python3 equalarm_block.py LMAX RMAX
import sys
LM,RM=int(sys.argv[1]),int(sys.argv[2])
def rho(L):
    lo,hi,o=1,L,[]
    for j in range(L):
        if j%2==0: o.append(hi); hi-=1
        else: o.append(lo); lo+=1
    return o
def F(L,r):
    p=rho(L); return [[(L*(i-1) if j%2==1 else L*(r-i))+p[j-1] for j in range(1,L+1)] for i in range(1,r+1)]
def graceful(f):
    lab=sorted(v for l in f for v in l); m=len(lab)
    ds=sorted(abs(a-b) for l in f for a,b in zip([0]+l,l))
    return lab==list(range(1,m+1)) and ds==list(range(1,m+1))
n=0
for L in range(1,LM+1):
    for r in range(1,RM+1):
        f=F(L,r); assert graceful(f)
        if r==1: continue
        c=(r+1)//2; gone=sorted(f[c-1]); assert gone==list(range(gone[0],gone[0]+L))
        assert gone[0]==L*(c-1)+(1 if r%2 else L//2+1)
        rest=[[v-L if v>gone[-1] else v for v in l] for k,l in enumerate(f) if k!=c-1]
        assert rest==F(L,r-1); n+=1
print('checked',n,'removals, L <=',LM,', r <=',RM,': all one block, all give F(L,r-1)')
