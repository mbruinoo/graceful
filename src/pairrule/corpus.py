# corpus.py: statistics of uniformly sampled T2+N build chains (output of pairmine NMAX SN SPT SEED FILE).
# usage: python3 corpus.py corpus14.txt [pertree_14.txt]
# Each chain: final line (edges on slots), start edge, then steps with vertices named by final slots.
import sys, collections
from collections import Counter, defaultdict

def parse(fn):
    chains=[]; cur=None
    for ln in open(fn):
        w=ln.split()
        if w[0]=='C':
            cur={'t':int(w[1]),'n':int(w[2]),'E':[tuple(map(int,x.split('-'))) for x in w[3:]],'steps':[]}; chains.append(cur)
        elif w[1]=='start': cur['start']=(int(w[2]),int(w[3]))
        else:
            d={'type':w[1]}; i=2
            while i<len(w): d[w[i]]=int(w[i+1]); i+=2
            cur['steps'].append(d)
    return chains

def tree_info(E,n):
    A=[[] for _ in range(n)]
    for a,b in E: A[a].append(b); A[b].append(a)
    def bfs(s):
        d=[-1]*n; d[s]=0; q=[s]
        for x in q:
            for y in A[x]:
                if d[y]<0: d[y]=d[x]+1; q.append(y)
        return d
    D=[bfs(v) for v in range(n)]
    ecc=[max(r) for r in D]; rad=min(ecc); centre=[v for v in range(n) if ecc[v]==rad]
    return A,D,centre

def main():
    ch=parse(sys.argv[1]); n=ch[0]['n']
    rel=Counter(); dist=Counter(); nN=Counter(); posN=Counter(); kN=Counter(); kT=Counter()
    deg_par_N=Counter(); deg_par_T=Counter(); leafatend=Counter(); Dfrac=Counter()
    sib_same_par_deg=Counter(); first_vs=Counter(); bothleaves=Counter(); legs=Counter(); diamN=Counter(); diamext=Counter(); t2leaf=Counter(); t2end_par=Counter()
    for c in ch:
        A,D,centre=tree_info(c['E'],n); deg=[len(a) for a in A]
        steps=c['steps']; cnt=0; m=2
        present=set(c['start'])
        def diam(P):
            P=list(P); x=P[0]; far=max(P,key=lambda v:D[x][v]); return max(D[far][v] for v in P)
        for j,s in enumerate(steps):
            if s['type']=='T2':
                kT[s['k']==0]+=1; deg_par_T[deg[s['par']]]+=1
                t2leaf[deg[s['new']]==1]+=1
                present.add(s['new'])
            else:
                cnt+=1; a,b=s['new1'],s['new2']
                if s['par2']==s['par1']: r='siblings (same parent)'
                elif s['par2']==a: r='l2 hangs on l1 (parent-child)'
                elif s['par1']==b: r='l1 hangs on l2'
                else: r='different parents'
                rel[r]+=1; dist[D[a][b]]+=1; posN[round(10*j/len(steps))]+=1; kN[s['k']]+=1
                deg_par_N[(deg[s['par1']],deg[s['par2']])]+=1
                bothleaves[(deg[a]==1, deg[b]==1)]+=1
                Dfrac[round(4*s['D']/s['m'])/4]+=1
                d0=diam(present); present.add(a); present.add(b); d1=diam(present)
                diamN[D[a][b]==d1]+=1; diamext[(D[a][b]==d1, d1-d0)]+=1
        nN[cnt]+=1
    tot=sum(rel.values())
    print(f"chains {len(ch)} on n={n}; N moves {tot}; steps per chain {sum(len(c['steps']) for c in ch)/len(ch):.2f}")
    print("N moves per chain:",dict(sorted(nN.items())))
    print("pair relation:",{k:f"{v} ({100*v/tot:.1f}%)" for k,v in rel.most_common()})
    print("tree distance l1-l2:",dict(sorted(dist.items())))
    print("both new vertices leaves of the final tree (l1,l2):",dict(bothleaves))
    print("position of N move in chain (tenths):",dict(sorted(posN.items())))
    print("k (shadow size) of N moves:",dict(sorted(kN.items())))
    print("D/m of N moves (quarters):",dict(sorted(Dfrac.items())))
    print("T2 at an end gap (k=0):",dict(kT))
    print("T2 grown vertex is a leaf of the final tree:",dict(t2leaf))
    print("N pair diametral in the tree after the move:",dict(diamN))
    print("(diametral, diameter increase) of N moves:",dict(sorted(diamext.items())))
main()
