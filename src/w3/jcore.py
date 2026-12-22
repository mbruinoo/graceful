# jcore.py NMAX CORE : from out/j<n> (joint.cpp n x: the pairs WITHOUT a joint line).  For every core on at most CORE nodes (w with the single leaf a) adds leaves on w until a joint line
# exists (it then exists for ever) or NMAX is reached.  Prints how many are settled, at which number of leaves, and the ones that never got one.
import sys; from collections import Counter
nm,co=int(sys.argv[1]),int(sys.argv[2]); bad={n:set(l.strip() for l in open(f'out/j{n}') if l[0] in '(') for n in range(6,nm+1)}
def parse(s):
    st=[[]]
    i=0
    while i<len(s):
        if s[i:i+2] in('[]','{}'): st[-1].append(s[i:i+2]); i+=2; continue
        if s[i]=='(': st.append([])
        else: x=st.pop(); st[-1].append(x)
        i+=1
    return st[0][0]
def enc(x): return x if isinstance(x,str) else '('+''.join(sorted(map(enc,x)))+')'
def add(x): 
    if isinstance(x,str): return x
    return [add(c) for c in x]+([[]] if '{}' in x else [])
def w_leaves(x): return 0 if isinstance(x,str) else (sum(c==[] for c in x)+1 if '{}' in x else max([w_leaves(c) for c in x] or [0]))
from plant import trees, parse as pp
K=Counter(); never=[]; tot=0
for n in range(6,co+1):
    for t in trees(n):
        ch=pp(t)
        if len(ch[0])<3: continue
        par={c:u for u in range(n) for c in ch[u]}; lv=[u for u in range(1,n) if not ch[u] and par[u]]; S=set()
        for y in lv:
            for a in lv:
                p,w=par[y],par[a]
                if p==w or len(ch[p])<2 or sum(not ch[c] for c in ch[w])>1: continue
                g=lambda u:'[]' if u==y else '{}' if u==a else '('+''.join(sorted(g(c) for c in ch[u]))+')'
                S.add(g(0))
        for s in S:
            tot+=1; x=parse(s); m=n; k=1
            while m<=nm and enc(x) in bad[m]: x=add(x); m+=1; k+=1
            if m>nm: never.append(s)
            else: K[k]+=1
print('cores',tot,'settled at k leaves on w:',dict(sorted(K.items())),'never up to',nm,'nodes:',len(never))
for s in never: print(s)
