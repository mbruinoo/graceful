# tips.py N : tip steps (p a leaf of T', deg v >= 3) on T' with N nodes, from ../count/out/rN.  Counts and zeros by: distance of p from v; whether T' is thin
# (no node but v has two leaves); whether T' is legs-only (every leaf not on v sits on a node of degree 2, except p itself, which may be a first leaf).
import sys; from collections import defaultdict
sys.path.insert(0,'../w3')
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
if __name__=='__main__':
    D=defaultdict(lambda:[0,0,None,None])
    for n in map(int,sys.argv[1:]):
        D.clear(); T={}
        for l in open('../count/out/r%d'%n):
            t=l.split()
            if int(t[2])<3 or t[8]!='1' or t[7]=='0': continue
            K,par,P=parse(t[6]); I=int(t[13]); lv=[sum(not K[c] for c in k) for k in K]
            thin=max(lv[1:])<2; lo=all(len(K[par[u]])==1 or par[u]==0 or u==P for u in range(1,len(K)) if not K[u])
            q=par[P]; dep=int(t[7])
            for key in ['all','thin' if thin else 'not thin','legs-only' if lo else 'other','depth %d'%min(dep,3)]+(['deg v=3 '+('thin' if thin else 'not thin')] if t[2]=='3' else []):
                d=D[key]; d[0]+=1; d[1]+=I==0
                if d[2] is None or I<d[2]: d[2],d[3]=I,t[6]
        for k in sorted(D): print(n,k,'cases %d zeros %d least %d %s'%tuple(D[k]))
