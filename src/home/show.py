# print a dumped line: brackets, slot of each node, loops of pi, sorted gaps
import sys
def line(w,n): return {l:((w>>(4*(l-1)))&15,((w>>(4*(l-1)))&15)+l) for l in range(1,n)}
def feats(B):
    n=len(B)+1;N=n-1;a=[[] for _ in range(n)]
    for l,(i,j) in B.items(): a[i].append(j);a[j].append(i)
    pi={};st=[(0,-1)]
    while st:
        u,p=st.pop()
        for w in a[u]:
            if w!=p: pi[w]=abs(w-u);st.append((w,u))
    cyc=[];seen=set()
    for x in pi:
        if x not in seen:
            c=[];y=x
            while y not in seen: seen.add(y);c.append(y);y=pi[y]
            cyc.append(len(c))
    sg=[]
    for s in range(1,N+1):
        X=[l for l,(i,j) in B.items() if i<s<=j]
        if min(X)==N-len(X)+1: sg.append((s,len(X)))
    peel=0
    return sorted(cyc,reverse=True),sg,a
if __name__=="__main__":
    for t in sys.stdin:
        nm,w,sz,m,h,d=t.split();n=nm.count('(');B=line(int(w),n);c,sg,a=feats(B)
        print(nm,"comp",sz,"of",m,"dist",d,"|"," ".join("%d-%d"%B[l] for l in range(n-1,0,-1)),"| loops",c,"gaps(s,K)",sg,"throat" if any(k==n-1 for s,k in sg) else "")
