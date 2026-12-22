# plant.py CMAX HUBS k1,k2,... [DEG]: every rooted tree on 4..CMAX nodes with deg v >= 3 (or = DEG), 1 or 2 nodes other than v made hubs by k more leaves (two hubs: k and about .7k, both orders)
import sys; from functools import lru_cache; from itertools import combinations_with_replacement as cw
@lru_cache(None)
def forests(m,mx):    # multisets of trees with m nodes in all, each at most mx nodes
    if m==0: return [()]
    r=[]
    for s in range(min(m,mx),0,-1):
        for c in range(1,m//s+1):
            for a in cw(trees(s),c):
                for b in forests(m-c*s,s-1): r.append(a+b)
    return r
@lru_cache(None)
def trees(n): return ['('+''.join(sorted(f))+')' for f in forests(n-1,n-1)]
def enc(ch,u,L): return '('+''.join(sorted([enc(ch,w,L) for w in ch[u]]+['()']*L.get(u,0)))+')'
def parse(s):
    st=[];ch=[]
    for c in s:
        if c=='(':
            ch.append([]); 
            if st: ch[st[-1]].append(len(ch)-1)
            st.append(len(ch)-1)
        else: st.pop()
    return ch
if __name__=='__main__':
    cm,h=int(sys.argv[1]),int(sys.argv[2]); K=list(map(int,sys.argv[3].split(','))); D=int(sys.argv[4]) if len(sys.argv)>4 else 0; seen=set()
    for n in range(4,cm+1):
        for t in trees(n):
            ch=parse(t); d=len(ch[0])
            if d<3 or (D and d!=D): continue
            for k in K:
                k2=max(1,int(.7*k))
                L=[{a:k} for a in range(1,n)] if h==1 else [{a:k,b:k2} for a in range(1,n) for b in range(1,n) if a!=b]
                for l in L:
                    s=enc(ch,0,l)
                    if s not in seen: seen.add(s); print(s)
