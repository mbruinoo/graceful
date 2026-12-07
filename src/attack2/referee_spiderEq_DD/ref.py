import sys
def even(a):
    m=8*a+16; L=[]
    for u in range(1,a+1):
        L.append(([4*a+9+u,4*a+7-u,3*a+5-u,2*u+1],[4*a+9+u,2*u+2,3*a+7+u,3*a+6-u]))
    for v in range(1,a+2):
        L.append(([7*a+14+v,7*a+13-v,6*a+11-v,2*v],[7*a+14+v,2*v+1,6*a+12+v,6*a+12-v]))
    L.append(([4*a+9,4*a+7,3*a+5,2*a+3],[4*a+9,2,3*a+7,5*a+10]))
    L.append(([7*a+14,7*a+13,6*a+11,3*a+6],[7*a+14,1,6*a+12,3*a+6]))
    L.append(([m,m//2,m//4,1],[m,m//2,m//4,m//4+1]))
    return m,L
def odd(a):
    m=8*a+20; L=[]
    for u in range(1,a+1):
        L.append(([7*a+19+u,7*a+16-u,6*a+13-u,2*u+1],[7*a+19+u,2*u+3,6*a+16+u,6*a+15-u]))
    for v in range(1,a+2):
        L.append(([4*a+11+v,4*a+9-v,3*a+7-v,2*v],[4*a+11+v,2*v+2,3*a+9+v,3*a+9-v]))
    L.append(([7*a+17,7*a+16,6*a+14,6*a+13],[7*a+17,1,6*a+15,2]))
    L.append(([7*a+18,3*a+7,2*a+5,2*a+3],[7*a+18,4*a+11,2*a+6,3]))
    L.append(([7*a+19,4*a+10,2*a+4,1],[7*a+19,3*a+9,5*a+13,5*a+14]))
    L.append(([8*a+20,6*a+15,4*a+11,4*a+9],[8*a+20,2*a+5,6*a+16,2*a+7]))
    return m,L
small={1:(4,[([4,3,2,1],None)]),
 2:(8,[([7,6,5,4],[7,1,6,2]),([8,3,2,1],[8,5,3,4])]),
 3:(12,[([10,9,8,6],[10,1,9,3]),([11,5,4,2],[11,6,2,4]),([12,7,3,1],[12,5,8,7])])}
def check(m,L):
    """from definition: centre 0; returns None if ok else reason"""
    if len(L)*4!=m: return "m != 4K"
    labs=[];lens=[]
    for nums,lab in L:
        prev=0;last=10**9
        for i,x in enumerate(lab):
            d=abs(x-prev); lens.append(d); labs.append(x)
            if d!=nums[i]: return "stated number != difference"
            if d>=last: return "not decreasing"
            last=d; prev=x
    if sorted(labs)!=list(range(1,m+1)): return "labels not perm"
    if sorted(lens)!=list(range(1,m+1)): return "lengths not perm"
    return None
if __name__=="__main__":
    N=int(sys.argv[1])
    for a in range(N+1):
        for f in (even,odd):
            r=check(*f(a))
            assert r is None,(f.__name__,a,r)
    # small: K=1 path labels from numbers 4,3,2,1 : labels 4,1,3,2 (derive: +4? 0->4,->1,->3,->2)
    assert check(4,[([4,3,2,1],[4,1,3,2])]) is None
    for K in (2,3):
        m,L=small[K]; assert check(m,L) is None,K
    print("all positives ok, a<=",N)
    # negative controls
    import copy
    bad=0;tot=0
    for f in (even,odd):
        for a in (0,1,2,5,30):
            m,L=f(a)
            for li in range(len(L)):
                for pos in range(4):
                    for dl in (1,-1):
                        L2=copy.deepcopy(L); L2[li][1][pos]+=dl
                        tot+=1
                        if check(m,L2) is not None: bad+=1
    print("perturbations rejected",bad,"of",tot)
    m,L=small[2]; L2=copy.deepcopy(L); L2[0][1][3]=3
    assert check(m,L2) is not None
    # swap two labels
    m,L=even(4); L[0][1][3],L[1][1][3]=L[1][1][3],L[0][1][3]; assert check(m,L) is not None
    # wrong decrease: reverse a leg's numbers
    m,L=even(3); n=L[0][0][::-1]; assert check(m,[(n,L[0][1])]+L[1:]) is not None
    print("controls ok")
