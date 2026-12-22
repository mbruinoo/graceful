# cover.py FILE SMAX [show] : FILE = lines of grow1.  For every skeleton (tree of the nodes that are not leaves, v and p marked) with at most SMAX nodes:
# which leaf numbers are covered by cones "a + c x (0,1,2,...)" from the lines?  v and p at their least leaf numbers (Lemma 1 does the rest).
import sys,itertools,numpy as np
from collections import defaultdict
def parse(s):
    # -> kids, leaves, clean, p
    K=[];L=[];C=[];st=[];p=None;i=0
    while i<len(s):
        c=s[i]
        if c in '([':
            K.append([]);u=len(K)-1
            if st:K[st[-1]].append(u)
            st.append(u)
            if c=='[':p=u
            j=i+1
            while s[j].isdigit():j+=1
            L.append(int(s[i+1:j]));cl=0
            if s[j]==':':cl=int(s[j+1]);j+=2
            C.append(cl);i=j
        else: st.pop();i+=1
    return K,L,C,p
def codes(K,p,u=0):
    # canonical skeleton code with all preorders giving it
    parts=[codes(K,p,c) for c in K[u]]
    idx=sorted(range(len(parts)),key=lambda i:parts[i][0])
    code=('[' if u==p else '(')+''.join(parts[i][0] for i in idx)+(']' if u==p else ')')
    groups=[list(g) for _,g in itertools.groupby(idx,key=lambda i:parts[i][0])]
    out=[]
    for pr in itertools.product(*[itertools.permutations(g) for g in groups]):
        seq=[i for g in pr for i in g]
        for ch in itertools.product(*[parts[i][1] for i in seq]):
            out.append([u]+[x for c in ch for x in c])
    return code,out
def load(f,smax):
    S=defaultdict(set)
    for l in open(f):
        l=l.strip()
        if l.count('(')+l.count('[')>smax: continue
        K,L,C,p=parse(l)
        d0=len(K[0]);m0=max(0,3-d0)
        if L[0]!=m0 or L[p]!=(0 if K[p] else 1): continue
        code,orders=codes(K,p)
        for o in orders:
            S[code].add((tuple(L[u] for u in o),tuple(0 if u in(0,p) else (C[u] if L[u] else 9) for u in o)))
    return S
def grid(cones,s,free,mn,top,lcm=12):
    G=np.zeros([top[i]-mn[i]+1 for i in free],bool)
    for a,c in cones:
        sl=[];ok=True
        for i in free:
            if a[i]>top[i]: ok=False;break
            if c[i]==9: sl.append(slice(a[i]-mn[i],a[i]-mn[i]+1))
            else: sl.append(slice(a[i]-mn[i],None,c[i]))
        if ok: G[tuple(sl)]=True
    return G
def info(code):
    K,L,C,p=parse(code.replace('(','(0').replace('[','[0'))
    s=len(K);mn=[1 if u and not K[u] else 0 for u in range(s)]
    mn[0]=max(0,3-len(K[0])); free=[u for u in range(s) if u not in(0,p)]
    return K,p,mn,free
def run(S,code):
    K,p,mn,free=info(code);cones=S[code]
    # drop cones inside others is not needed; top = largest start + 12 (all clean sizes 1..4 divide 12)
    top=[max(a[i] for a,c in cones)+12 for i in range(len(K))]
    if len(free)>3: top=[max(a[i] for a,c in cones)+4 for i in range(len(K))]
    if len(free)>3: cones=[(a,c) for a,c in cones if all(x!=3 for x in c)]
    if not free: return free,mn,top,np.array(bool(cones))
    return free,mn,top,grid(cones,len(K),free,mn,top)
if __name__=='__main__':
    S=load(sys.argv[1],int(sys.argv[2])); show='show' in sys.argv; st=defaultdict(lambda:[0,0])
    for code in sorted(S,key=lambda c:(len(c),c)):
        free,mn,top,G=run(S,code);s=len(code)//2;st[s][0]+=1;bad=np.argwhere(~G) if G.ndim else ([] if G else [()])
        if len(bad)==0: st[s][1]+=1
        elif show:
            b=[tuple(int(x)+mn[f] for x,f in zip(q,free)) for q in bad]; b.sort(key=lambda q:(sum(q),q)); print(code,'v',mn[0],'uncovered',len(b),'of',G.size,b[:6],'...',b[-1])
    for s in sorted(st): print('skeleton nodes',s,': skeletons',st[s][0],'settled for all leaf numbers',st[s][1])
