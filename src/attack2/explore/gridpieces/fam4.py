"""Explicit rule for (L,2,2,2,2): m = L+8 = 5p+s. Holes near 2m/5 and 4m/5 (a 2-cycle of the
tent map), and in two classes two legs start near 3m/5 instead of at the top."""
from spiral import spiral, shadow_map
from check import check_deal
def short4(L):
    m=L+8; p,s=divmod(m,5)
    if s==3: return [[m-3,2*p],[m-2,4*p+2],[m-1,2*p-3],[m,4*p-1]]
    if s==4: return [[3*p,4*p],[3*p+1,4*p+3],[m-1,2*p-1],[m,4*p+1]]
    if s==0: return [[m-3,2*p-2],[m-2,2*p-4],[m-1,4*p-1],[m,4*p-3]]
    if s==1: return [[3*p-2,4*p],[3*p-1,2*p-2],[3*p,4*p-1],[m,4*p-2]]
    if s==2: return [[m-3,4*p+1],[m-2,4*p-1],[m-1,2*p],[m,2*p-2]]
def rule4(L):
    m=L+8; sh=short4(L); H={v for l in sh for v in l}
    if len(H)!=8 or min(H)<1: return None
    return [spiral(m,H)[1:]]+sh
if __name__=="__main__":
    import sys
    bad=[L for L in range(1,int(sys.argv[1])+1) if not (rule4(L) and check_deal(rule4(L),[L,2,2,2,2])[0])]
    print("rule4 fails for L in",bad)
    # shadow table: affine in p?
    for s in range(5):
        rows=[]
        for p in (200,201):
            m=5*p+s; L=m-8; sh=short4(L); H={v for l in sh for v in l}
            smap=shadow_map(m,H); rows.append((sh,smap))
        (sh0,s0),(sh1,s1)=rows
        def aff(v0,v1,p=200): a=v1-v0; return f"{a}p{v0-a*p:+d}"
        print(f"m=5p+{s}:")
        for (a,c),(a1,c1) in zip(sh0,sh1):
            print(f"   leg 0->{aff(a,a1)}->{aff(c,c1)}: lengths {aff(a,a1)}, {aff(a-c,a1-c1)};  shadow(first)={aff(s0[a],s1[a1])}, shadow(second)={aff(s0[c],s1[c1])}")
