# Coordinator's own implementation of the hub-set families, typed from the tables in REPORT.md
# (written without reading allj.py), checked against the definition.
def fam(J):
    """returns (slot: {hub:e}, leaves: {hub:[low leaves]}, hooked)"""
    e={}; f={}
    def L(h,x): f.setdefault(h,[]).append(x)
    if J%4==1:
        s=(J-1)//4; k=2*s
        for i in range(1,k+2): e[J-1+i]=J-1+2*i
        for i in range(k+2,J+1): e[i-1]=2*i-1
        for j in range(1,s+1): L(k+j,k+1-j)
        L(k+s+1,4*k+2-s)
        for j in range(1,s+1): L(k+s+1+j,s+1-j)
        L(2*k+2,3*k+2)
        for j in range(1,s+1): L(2*k+2+j,4*k+3-j)
        for j in range(1,s): L(2*k+2+s+j,3*k+2+s-j)
        return e,f,False
    if J%4==0:
        s=J//4; k=2*s
        for h in range(k,2*k): e[h]=4*k-h
        for h in range(2*k+1,3*k+1): e[h]=6*k+1-h
        for j in range(1,s+1): L(k-1+j,k-j)
        L(k+s,3*k+s)
        for j in range(1,s): L(k+s+j,s-j)
        for j in range(1,s+1): L(2*k+j,4*k+1-j)
        for j in range(1,s): L(2*k+s+j,3*k+s-j)
        L(3*k,2*k)
        return e,f,False
    if J%4==3:
        s=(J-3)//4; k=2*s+1
        for h in range(k+1,2*k+2): e[h]=4*k+3-h
        for h in range(2*k+2,3*k+2): e[h]=6*k+4-h
        for j in range(1,s+2): L(k+j,k-j)
        L(k+s+2,3*k+s+3)
        for j in range(1,s): L(k+s+2+j,s-j)
        L(2*k+2,k); L(2*k+2,4*k+2)
        for j in range(1,s): L(2*k+2+j,4*k+2-j)
        L(2*k+2+s,3*k+s+2)
        for j in range(1,s+1): L(2*k+2+s+j,3*k+s+2-j)
        return e,f,True
    r=(J-2)//4; k=2*r+1
    e[k-1]=2*k+2
    for h in range(k+1,k+r): e[h]=4*k+2-h
    for h in range(k+r,2*k-1): e[h]=4*k+1-h
    e[2*k]=2*k+1
    for h in range(2*k+1,2*k+r): e[h]=6*k+1-h
    e[2*k+r]=2*k+r+3
    for h in range(2*k+r+1,3*k+1): e[h]=6*k+2-h
    L(k-1,k-2)
    for j in range(1,r): L(k+j,k-2-j)
    L(k+r,3*k+r)
    for j in range(1,r): L(k+r+j,r-j)
    L(2*k+1,2*k-1); L(2*k+1,4*k-1)
    for j in range(1,r): L(2*k+1+j,4*k-1-j)
    for j in range(1,r): L(2*k+r+j,3*k+r-j)
    L(3*k-1,k); L(3*k,4*k)
    return e,f,True
def stems(J,M):
    e,f,hk=fam(J); out=[]
    for h in sorted(e):
        if not hk: out.append((J*M+e[h],h,f[h]+[e[h]+J*t for t in range(1,M)]))
        elif h==J: out.append((J*M+J+2,h,[J+1+J*t for t in range(1,M+1)]))
        elif h==J+1: out.append((J*M+J,h,f[h]+[2*J+J*t for t in range(1,M-1)]))
        else: out.append((J*M+e[h]+1,h,f[h]+[e[h]+J*t for t in range(1,M)]))
    return out
def ok(J,M,st):
    m=J*(M+2); labs=[0]; lens=[]
    if len(st)!=J: return False
    for mid,hub,lv in st:
        if len(lv)!=M: return False
        labs+=[mid,hub]+lv; a=mid; b=abs(mid-hub); lens+=[a,b]
        if a<=b: return False
        for l in lv:
            c=abs(l-hub); lens.append(c)
            if b<=c: return False
    return sorted(labs)==list(range(m+1)) and sorted(lens)==list(range(1,m+1))
if __name__=="__main__":
    bad=[]
    for J in range(4,201):
        if J==6: continue
        hk=J%4 in(2,3)
        for M in list(range(2 if hk else 1,41))+[97]:
            try: g=ok(J,M,stems(J,M))
            except Exception as x: g=False
            if not g: bad.append((J,M))
    print("failures:",bad[:20],len(bad))
