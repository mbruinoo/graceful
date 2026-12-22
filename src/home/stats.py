# outside home against all lines: shares of simple features. usage: stats.py outside.txt all.txt
import sys,random
from show import line,feats
def st(L):
    r=[0]*6
    for t in L:
        nm,w,*_=t.split();n=nm.count('(');B=line(int(w),n);c,sg,a=feats(B);N=n-1;rd=set()
        for s,K in sg:
            for q in (s-(n-K),s+n-K-1):
                if 0<q<=N and len(a[q])<len(a[0]): rd.add(q)
        r[0]+=any(k==N for s,k in sg);r[1]+=c[0]>=5;r[2]+=c[0]<=3;r[3]+=len(rd)==0;r[4]+=len(rd)>=3;r[5]+=B[N-1][0]==0
    return ["%.3f"%(x/len(L)) for x in r]
o=open(sys.argv[1]).readlines();a=open(sys.argv[2]).readlines();T={l.split()[0] for l in o};b=[l for l in a if l.split()[0] in T];R=random.Random(1)
print("shares of: throat | longest loop >= 5 | <= 3 | no node ready | 3 or more ready | two longest on v")
print("outside",len(o),st(o));print("all lines of the same trees",st(R.sample(b,min(len(b),20000))));print("all lines of all trees",st(R.sample(a,20000)))
