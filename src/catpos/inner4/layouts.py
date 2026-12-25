"""INNER4, section 2: every layout of the table built from random small pieces. For each layout the joints are written exactly as in the text (JOINTS);
labelled pieces that satisfy them are stacked in the printed order and the whole labelling is tested from the definition; pieces that break one joint must give a wrong labelling."""
import random,itertools,sys
from functools import lru_cache
def words(n):                                     # words of n nodes without 000
    if n==0: return ['']
    return [w for c,k in(('0',1),('1',2)) if n>=k for w in (c+x for x in words(n-k)) if '000' not in w]
def sizes(w): r=[0,0]; [(r.__setitem__(i%2,r[i%2]+1), r.__setitem__(1-i%2,r[1-i%2]+(c=='1'))) for i,c in enumerate(w)]; return r
@lru_cache(None)
def labs(w):                                      # all alpha-labellings: (places of steps, places of leaves or None), side of step i = i mod 2
    S=sizes(w); out=[]; st=[]; le=[]
    def go(i,us,su):
        if i==len(w): out.append((tuple(st),tuple(le))); return
        k=i%2
        for x in range(S[k]):
            if (k,x) in us or (i and x+st[-1] in su): continue
            u=us|{(k,x)}; q=su|({x+st[-1]} if i else set()); st.append(x)
            if w[i]=='0': le.append(None); go(i+1,u,q); le.pop()
            else:
                for y in range(S[1-k]):
                    if (1-k,y) not in u and x+y not in q: le.append(y); go(i+1,u|{(1-k,y)},q|{x+y}); le.pop()
            st.pop()
    go(0,frozenset(),frozenset()); return out
# word order, height order (low to high), joints: (piece left of the cut, piece right of it) -> depth-or-place equation written as (quantity left, quantity right)
# d(P,-1,...) = depth of the last step of P inside the stack of P and the named pieces; p = place. +Q: nodes of Q on the side of the step are added.
T={'S':('XBMY','XMBY',[('X','d','','B','p','M'),('B','p','','M','d',''),('M','d','B','Y','p','')]),
 'L0':('XBMY','MBXY',[('X','p','','B','d',''),('B','p','','M','d',''),('M','d','BX','Y','p','')]),
 'L1':('XBMY','MXBY',[('X','d','','B','p',''),('B','p','X','M','d',''),('M','d','BX','Y','p','')]),
 'L2':('XBMNY','NXBMY',[('X','d','','B','p',''),('B','d','','M','p',''),('M','p','XB','N','d',''),('N','d','XBM','Y','p','')]),
 'L4':('XBMNY','NMXBY',[('X','d','','B','p',''),('B','p','X','M','d',''),('M','p','','N','d',''),('N','d','XBM','Y','p','')]),
 'L6':('XBMNY','NMBXY',[('X','p','','B','d',''),('B','p','','M','d',''),('M','p','','N','d',''),('N','d','XBM','Y','p','')]),
 'L7':('XBMNY','NXMBY',[('X','d','','B','p','M'),('B','p','','M','d',''),('M','p','X','N','d',''),('N','d','XBM','Y','p','')]),
 'W':('XMBNY','NXBMY',[('X','d','','M','p','B'),('M','p','','B','d',''),('B','p','X','N','d',''),('N','d','XBM','Y','p','')]),
 'I':('XMBY','MBXY',[('X','p','','M','d','B'),('M','d','','B','p',''),('B','d','X','Y','p','')]),
 'R2':('XMBNY','XNBMY',[('X','d','','M','p','NB'),('M','p','','B','d',''),('B','p','','N','d',''),('N','d','BM','Y','p','')]),
 'U':('XBY','BXY',[('X','p','','B','d',''),('B','d','X','Y','p','')])}
def run(seconds=20,seed=1):
    import time
    g=random.Random(seed); cnt={k:[0,0,0] for k in T}; t0=time.time(); pool=[w for n in range(1,8) for w in words(n)]
    while time.time()-t0<seconds:
        name=g.choice(list(T)); order,stack,J=T[name]; P={q:g.choice(pool) for q in order}; w=''.join(P[q] for q in order)
        if '000' in w: continue
        off={}; o=0
        for q in order: off[q]=o; o+=len(P[q])
        num={q:[sizes(P[q])[(s+off[q])%2] for s in (0,1)] for q in order}         # nodes of the piece on global side s
        L={q:g.choice(labs(P[q])) for q in order}
        # try to satisfy the joints one after the other by picking labellings
        def val(q,end,kind,plus):
            i=0 if end==0 else len(P[q])-1; s=(off[q]+i)%2; x=L[q][0][i]; x=x if kind=='p' else num[q][s]-1-x; return x+sum(num[r][s] for r in plus)
        ok=True; hit=0
        for a,ka,pa,b,kb,pb in J:
            c=[l for l in labs(P[b])]; g.shuffle(c)
            for l in c:
                L[b]=l
                if val(a,1,ka,pa)==val(b,0,kb,pb): hit+=1; break
            else: ok=False
        joints=all(val(a,1,ka,pa)==val(b,0,kb,pb) for a,ka,pa,b,kb,pb in J); low=[0,0]; st=[0]*len(w); lf=[None]*len(w)
        for q in stack:
            for i in range(len(P[q])):
                s=(off[q]+i)%2; st[off[q]+i]=L[q][0][i]+low[s]
                if L[q][1][i] is not None: lf[off[q]+i]=L[q][1][i]+low[1-s]
            low=[low[s]+num[q][s] for s in (0,1)]
        es=[st[i]+st[i+1] for i in range(len(w)-1)]+[st[i]+lf[i] for i in range(len(w)) if lf[i] is not None]
        right=sorted(es)==list(range(sum(low)-1)); cnt[name][0 if joints and right else 1 if joints!=right else 2]+=1
    print('layout: joints hold and labelling right | the two disagree | both fail'); [print(' %-3s'%k,*v) for k,v in cnt.items()]; return sum(v[1] for v in cnt.values())
if __name__=='__main__': sys.exit(run(float(sys.argv[1]) if len(sys.argv)>1 else 20)>0)
