# Lonely zigzag, checked from the definition (nothing shared with zig.cpp): all graceful lines of the path with v on slot 0, legs k and 1.
# number the brackets s = 1 (longest) .. N. Against Z the changed numbers s_1 < s_2 < ... must satisfy s_1 <= 3, s_(i+1) <= 2 s_i, N <= 2 s_last - 1.
import sys
def lines(k):
    N=k+1
    for leaf in range(1,N+1):
        used=1|1<<leaf;out=[]
        def go(u,sl,ln,P):
            if len(P)==N: out.append(dict(P));return
            for w in range(1,N+1):
                if not sl>>w&1 and not ln>>abs(w-u)&1: go(w,sl|1<<w,ln|1<<abs(w-u),P+[(abs(w-u),min(u,w))])
        go(0,used,1<<leaf,[(leaf,0)])
        yield from out
for k in range(3,int(sys.argv[1])+1):
    N=k+1;Z={N:0};Z.update({l:(N-l)//2 for l in range(1,N)});c=0;near=99;z=0;worst=0
    for L in lines(k):
        c+=1;S=[N-l+1 for l in range(N,0,-1) if L[l]!=Z[l]]
        if not S: z+=1;continue
        assert S[0]<=3 and N<=2*S[-1]-1 and all(b<=2*a for a,b in zip(S,S[1:])),(k,S)
        near=min(near,len(S));worst=max(worst,max([b/a for a,b in zip(S,S[1:])]+[0]))
        assert 3*2**len(S)>=N+1
    assert z==1;print("k",k,"lines",c,"nearest differs in",near,"largest s_(i+1)/s_i %.2f"%worst)
# which nodes of Z are ready (sorted-gap rule), N = 4 .. 300: exactly the low slots, the slots N-1 .. (N+1)/2, and slot N only when N = 1 mod 3
for N in range(4,301):
    B=[(0,N)]+[((N-l)//2,(N-l)//2+l) for l in range(N-1,0,-1)];cr=[0]*(N+2);short=[10**9]*(N+2)
    for i,j in B:
        for s in range(i+1,j+1): cr[s]+=1;short[s]=min(short[s],j-i)
    assert all(short[s]==N-cr[s]+1 for s in range(1,N+1))        # every gap of Z is sorted
    R={q for s in range(1,N+1) for q in (s-(N+1-cr[s]),s+N-cr[s]) if 0<q<=N}
    assert (N in R)==(N%3==1),N
print("slot N of Z is ready exactly for N = 1 mod 3, N = 4..300; every gap of Z is sorted")
