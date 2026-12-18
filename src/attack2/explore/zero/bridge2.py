# Labellings of a bridge (T,v) with v=0, shown as: labels of half A, labels of half B, and the gap pattern.
import sys
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '6']
TARGET=sys.argv[2] if len(sys.argv)>2 else '((()()())(()))'
exec(open('../gog/levels.py').read().split('level={')[0])
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
def comp(adj,w,v):
    S={w}; st=[w]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y!=v and y not in S: S.add(y); st.append(y)
    return S
m=M
for pos in all_graceful(m):
    adj=[[] for _ in range(m+1)]
    for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
    if len(adj[0])!=2 or ahu(adj,0)!=TARGET: continue
    a,b=adj[0]
    A=sorted(comp(adj,a,0)); B=sorted(comp(adj,b,0))
    for X,Y,x,y in ((A,B,a,b),(B,A,b,a)):
        q=remove(pos,set(Y))
        ed=sorted((u,w) for u in range(m+1) for w in adj[u] if w>u)
        print('0 |',X,'root',x,'|',Y,'root',y,'| rest graceful after closing:',bool(q),'| edges',ed)
