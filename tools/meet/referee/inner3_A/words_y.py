"""Real words along the worst curves of short_y.py. words_y.py T...: t = T, R = 2T + 1; prints "word v lf t" for a few neighbours of v."""
import sys
C=[((.138,.204),(.384,1.189,1.25,1.507,1.796),(1.09,2,1.7,.5,.79)),((.126,.235),(.007,.427,1.125,1.184,1.765),(2,1.01,2,2,.59)),((.122,.243),(.224,.407,1.204,1.619,1.757),(.56,1.49,2,.5,.5)),((.177,.149),(.236,1.203,1.851),(.92,2,.5)),((.205,.107),(.244,1.339,1.504,1.581,1.893),(1,2,2,.5,2)),((.209,.105),(.315,1.391,1.763,1.895),(1.31,2,.5,1.76))]
def word(ab,cut,sl,T):                      # R = side of odd steps; follow the target O(r) greedily
    (a,b)=ab; w=[]; r=o=0; tgt=[(b,a/b)]+[(b+c,s) for c,s in zip(cut,sl)]; v=None; k=0; base=(0,0)
    while r<2*T+1:
        x=r/T
        while k<len(tgt)-1 and x>=tgt[k][0]:
            if k==0: v=len(w)
            base=(r,o); k+=1
        s=tgt[k][1]; want=base[1]+(r-base[0])*s; on=len(w)%2==1      # on R
        leaf=(o<want) if on else (o>want)                             # leaf of an R-step adds to O, leaf of an O-step adds to R
        if s>=1 and not on: leaf=o>want+1
        if s<=1 and on: leaf=o<want-1
        if not leaf and w[-2:]==['0','0']: leaf=True
        w.append('1' if leaf else '0'); r+=on or leaf; o+=(not on) or leaf
    return "".join(w),v
if __name__=="__main__":
    for T in map(int,sys.argv[1:]):
        for c in C:
            w,v=word(*c,T); R=sum((i%2==1)+((i%2==0) and q=='1') for i,q in enumerate(w))
            for dv in range(-6,7,1):
                u=v+dv
                if u%2==1: print(w,u,0,(R-1)//2)
                elif w[u]=='1': print(w,u,1,(R-1)//2)
