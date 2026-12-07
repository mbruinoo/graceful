# Independent referee checker for Theorem BP / BP3 / BP4 (not bp.py).
import sys, itertools
def tau(u,h): b=2*h+1; return h-((u+2*h)%b)
def is_top_block(legs, m):
    labels=[];lengths=[]
    for leg in legs:
        prev=0; last=None
        for x in leg:
            L=abs(x-prev)
            if last is not None and not L<last: return False,'not decreasing'
            labels.append(x); lengths.append(L); prev=x; last=L
    if len(set(labels))!=len(labels): return False,'repeat label'
    if len(set(lengths))!=len(lengths): return False,'repeat length'
    if set(labels)!=set(lengths): return False,'label set != length set'
    N=len(labels)
    if set(labels)!=set(range(m+1,m+N+1)): return False,'not [m+1,m+N]'
    return True,''
def is_skeleton(legs):
    labels=[];lengths=[]
    for leg in legs:
        prev=0; last=None
        for x in leg:
            if x<=0: return False,'nonpositive label'
            L=abs(x-prev)
            if last is not None and not L<last: return False,'not decreasing'
            labels.append(x); lengths.append(L); prev=x; last=L
    if len(set(labels))!=len(labels) or set(labels)!=set(lengths) or len(set(lengths))!=len(lengths): return False,'sets'
    return True,''
def band(legs,h):
    out=[]
    for leg in legs:
        for u in range(-h,h+1):
            v=u; new=[]
            for x in leg:
                new.append(x+v); v=tau(v,h)
            out.append(new)
    return out
def block(skel,h,m):
    legs=band(skel,h)
    used={x for l in legs for x in l}
    top=max(used)
    leaves=[[x] for x in range(m+1,top+1) if x not in used]
    return legs+leaves, len(leaves)
# tau checks
for h in range(0,30):
    T=[tau(u,h) for u in range(-h,h+1)]
    assert sorted(T)==list(range(-h,h+1))
    assert sorted(u-tau(u,h) for u in range(-h,h+1))==list(range(-h,h+1))
print('tau ok h<=29')
rows={
 2: lambda c,b:[[2*c,c]],
 3: lambda c,b:[[3*c,c,2*c]],
 4: lambda c,b:[[3*c+b,c,2*c+b,c+b]],
}
cnt=0
for m in range(0,13):
    for b in range(1,2*m+2,2):
        h=(b-1)//2; c=m+1+h
        for L,f in rows.items():
            sk=f(c,b); ok,_=is_skeleton(sk); assert ok
            legs,a=block(sk,h,m); ok,why=is_top_block(legs,m)
            assert ok,(L,m,b,why)
            exp={2:m-h,3:2*m+1-b,4:2*m+1-b}[L]
            assert a==exp,(L,m,b,a,exp); cnt+=1
print('rows L=2,3,4 ok, m<=12, odd b<=2m+1:',cnt,'blocks')
# unequal-gap skeletons: rows for L=5,7,8 and L=4 with free c2>=c (gaps b and c2), two-leg skeletons
rows2={
 4: lambda c,b:[[3*c+b,c,2*c+b,c+b]],
 5: lambda c,b:[[4*c+2*b,c+b,3*c+b,2*c,c]],
 7: lambda c,b:[[4*c+3*b,c,3*c+3*b,c+b,2*c+3*b,c+2*b,2*c+2*b]],
 8: lambda c,b:[[4*c+4*b,c,3*c+4*b,c+b,2*c+4*b,c+2*b,2*c+3*b,c+3*b]],
}
tested=0
for m in range(0,13):
    for b in range(1,2*m+2,2):
        h=(b-1)//2; c=m+1+h
        for L,f in rows2.items():
            for c2 in range(c,c+6):
                cc=max(c2,2*b) if L==5 else c2
                sk=f(cc,b); S=sorted(sk[0])
                assert all(S[i+1]-S[i]>=b for i in range(len(S)-1)),(L,m,b)
                assert is_skeleton(sk)[0]
                legs,a=block(sk,h,m); ok,why=is_top_block(legs,m); assert ok,(L,m,b,c2,why); tested+=1
                if c2==c:
                    if L==5 and m>=3*h+1: assert a==3*m+1-h
                    if L in(7,8): assert a==3*m-3*h
print('L=4,5,7,8 rows with c2 in [c,c+5], m<=12:',tested,'blocks ok, leaf counts match table')
# a hand-made two-leg skeleton with unequal gaps: legs (8,4),(1)*? -> use scaled spider deal (3,1,2)+(… )
# two-leg skeletons found by small search, then scaled non-uniformly is impossible; use t*S + check gaps
sk2=[[[8,4],[1]] , [[9,3,6],[1],[2]] ]
for sk in sk2:
    print(sk,'is skeleton:',is_skeleton(sk))
# counterexample for 'Sigma^b is a skeleton' without min S > h
sk=[[8,4],[1]]
for b in (3,):
    h=1; print('band of',sk,'b=3:',band(sk,h),is_skeleton(band(sk,h)))
