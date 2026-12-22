# tally.py n.. : exact table for legs-only (T, v) on n nodes, deg v >= 3, not a star.  Reads ../count/out/r(n-1).
# For each tip: number of lines of T with v on 0 in which it comes off alone.  Then the tournament of one-sentence rules.
import sys; from collections import defaultdict
def parse(s):
    st=[];K=[];P=None;par=[]
    for c in s:
        if c in '([':
            K.append([]);par.append(st[-1] if st else -1)
            if st: K[st[-1]].append(len(K)-1)
            if c=='[': P=len(K)-1
            st.append(len(K)-1)
        else: st.pop()
    return K,par,P
def code(K,u): return '('+''.join(sorted(code(K,c) for c in K[u]))+')'
def table(n):
    T=defaultdict(dict)
    for l in open('../count/out/r%d'%(n-1)):
        t=l.split()
        if int(t[2])<3 or t[8]!='1' or t[7]=='0': continue
        K,par,P=parse(t[6]); K.append([]); par.append(P); K[P].append(len(K)-1)
        if any(not K[u] and par[u] and len(K[par[u]])!=1 for u in range(1,len(K))): continue
        q=P; L=2                                   # leg length in nodes; q = node the leg hangs on
        while par[q]>0 and len(K[par[q]])==1: q=par[q]; L+=1
        q=par[q]; d=0; u=len(K)-1
        while u: u=par[u]; d+=1
        T[code(K,0)][(L,q==0,len(K[q])+(q>0),d,code2(K,par,len(K)-1))]=int(t[13])
    return T
def code2(K,par,y):
    def f(u): return '[]' if u==y else '('+''.join(sorted(f(c) for c in K[u]))+')'
    return f(0)
RULES={'tip farthest from v':lambda t:t[3],'tip nearest to v':lambda t:-t[3],'tip of the longest leg':lambda t:t[0],'tip of the shortest leg':lambda t:-t[0],
 'tip on the busiest node':lambda t:t[2],'tip on the least busy node':lambda t:-t[2],'tip of a leg on v':lambda t:t[1],'tip of a leg not on v':lambda t:not t[1]}
if __name__=='__main__':
    dead={}; best=defaultdict(int); tot=0
    for n in map(int,sys.argv[1:]):
        T=table(n); z=sum(1 for a in T.values() for x in a.values() if x==0); c=sum(map(len,T.values()))
        s=min((max(a.values()),k) for k,a in T.items()); w=min((x,k[4]) for a in T.values() for k,x in a.items())
        print(f'{n} nodes: trees {len(T)}, tips {c}, tips that never come off {z}; least best tip {s[0]} {s[1]}; least tip {w[0]} {w[1]}')
        for r,f in RULES.items():
            top=0; zero=0
            for k,a in T.items():
                m=max(map(f,a)); S=[a[t] for t in a if f(t)==m]
                top+=max(S)==max(a.values()); zero+=min(S)==0
            print(f'    {r:28s} has the most lines in {top}/{len(T)} trees; some such tip never comes off in {zero}')
