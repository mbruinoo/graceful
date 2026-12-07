import sys
def cp_target(h,s):
    c=2*h+2-s
    T=set(range(c-h,c+h+1))-set(range(c-s+1,c+s,2))
    return T
def is_cp(h,s,sig):  # sig: list index 0..n-1 -> value
    n=2*h+1-s
    if len(sig)!=n or sorted(sig)!=list(range(1,n+1)): return False
    return sorted(i+1+sig[i] for i in range(n))==sorted(cp_target(h,s)) and len(cp_target(h,s))==n
def valid_block(m,legs):
    k=len(legs)
    labs=[]; outs=[]; ds=[]
    for u,v in legs:
        d=abs(v-u)
        if not d<u: return False
        labs+= [u,v]; outs.append(v); ds.append(d)
    if sorted(labs)!=list(range(m+1,m+2*k+1)): return False
    if sorted(ds)!=sorted(outs): return False
    if len(set(outs))!=k: return False
    return True
def frame(m,t,P,f,g,sig):
    # f: dict i->P ; g: dict e->[1,t]; sig dict/list 1-indexed via function
    w0=3*m+1+t; legs=[]
    for i in range(1,t+1): legs.append((w0+m+i+f[i], m+i))
    for e in P: legs.append((2*m+1+t+e-g[e], w0+e))
    for i in range(1,2*m+2-t): legs.append((2*m+2*t+i+sig[i-1], m+t+i))
    return legs
def lower(m,s,sig):
    t=s; P=[m+2-t+2*j for j in range(t)]
    f={i:m+t+2-2*i for i in range(1,t+1)}
    g={m-t+2*j:j for j in range(1,t+1)}
    return frame(m,t,P,f,g,sig)
def upper(m,s,sig):
    a=m-s; t=m+1+a
    P=list(range(1,a+1))+list(range(a+1,2*m+2-a,2))+list(range(2*m+2-a,2*m+2))
    assert len(P)==t
    g={}
    for j in range(1,t+1): g[j+sig[j-1]-a-1]=j
    f={i:sig[t-i]-i+m+1 for i in range(1,t+1)}
    core=list(range(1,s+1))
    return frame(m,t,P,f,g,core)
