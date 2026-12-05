# Coordinator's own implementation typed from REPORT.md tables (without reading family.py); definition check.
def fam(J):
    e={}; f={}
    if J%4==3:
        s=(J-3)//4; k=2*s+1
        e[k]=2*k+1; e[k+1]=2*k+3
        for h in range(k+3,k+s+4): e[h]=4*k+8-h
        for h in range(k+s+4,2*k+3): e[h]=4*k+6-h
        for h in range(2*k+3,2*k+s+2): e[h]=6*k+5-h
        for h in (2*k+s+2,2*k+s+3): e[h]=5*k+6-h
        for h in range(2*k+s+4,3*k+2): e[h]=6*k+7-h
        f[k]=k+2; f[k+1]=1
        for j in range(1,s): f[k+2+j]=k-j
        f[k+s+2]=3*k+s+2
        for j in range(1,s+1): f[k+s+2+j]=k-s+1-j
        f[2*k+2]=4*k+3
        for j in range(1,s+1): f[2*k+2+j]=4*k+2-j
        for j in range(1,s+1): f[2*k+2+s+j]=4*k+1-s-j
        return e,f
    r=(J-2)//4; k=2*r+1
    e[1]=2*k; e[k]=3*k+1
    for h in range(k+3,2*k+2): e[h]=4*k+3-h
    for h in range(2*k+2,3*k+1): e[h]=6*k+2-h
    f[1]=k+1; f[k]=k+2
    for i in range(r): f[3*k-i]=3*k+1+i
    if r%2==0:
        q=r//2
        for j in range(1,r): f[k+2+j]=k-j
        f[k+r+2]=3*k+r+2
        for j in range(1,r+1): f[k+r+2+j]=k-r+1-j
        for m in range(q): f[2*k+2+2*m]=4*k-2-2*m
        for m in range(q): f[2*k+3+2*m]=4*k+1-2*m
    else:
        t=(r-1)//2
        for j in range(1,3*t+1): f[k+2+j]=k-j
        f[k+3*t+3]=3*k+3*t+3
        for j in range(1,t+1): f[k+3*t+3+j]=t+2-j
        f[2*k+1]=3*k+2*t+2
        for j in range(1,t): f[2*k+1+j]=4*k-j
        f[2*k+t+1]=t+2
        for j in range(1,t+1): f[2*k+t+1+j]=4*k-t-j
        f[2*k+2*t+2]=4*k+1
    return e,f
def ok(J):
    e,f=fam(J); m=3*J
    if len(e)!=J or set(e)!=set(f): return False
    labs=[0]; lens=[]
    for h in e:
        mid=J+e[h]; a=mid; b=mid-h; c=abs(f[h]-h)
        if not a>b>c>0: return False
        labs+=[mid,h,f[h]]; lens+=[a,b,c]
    return sorted(labs)==list(range(m+1)) and sorted(lens)==list(range(1,m+1))
bad=[J for J in range(7,3001) if J%4 in(2,3) and J!=6 and not (lambda: ok(J))()]
print("checked",sum(1 for J in range(7,3001) if J%4 in(2,3)),"failures",bad[:10])
