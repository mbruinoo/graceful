"""Independent of the C++: every line with a gap for side sizes a, b (at most CAP edges per node), its jumps, and the
smallest requests (r on place t, at most one pin per end) whose lines are all rigid and never reach a non-rigid line by
jumps that keep r and the pinned places.  stuck.py N [CAP]"""
import sys
from itertools import product
def lines(a,b,cap):
    n=a+b; out=[]
    for ch in product(*[[(i,s-i) for i in range(a) if 0<=s-i<b] for s in range(n-1)]):
        ad={v:set() for v in range(n)}
        for i,j in ch: ad[i].add(a+j); ad[a+j].add(i)
        if max(map(len,ad.values()))>cap: continue
        seen={0}; st=[0]
        while st:
            for w in ad[st.pop()]:
                if w not in seen: seen.add(w); st.append(w)
        if len(seen)==n: out.append(ch)
    return out
def nb(ch,a):
    ad={v:[] for v in range(a+max(j for _,j in ch)+1)}
    for i,j in ch: ad[i].append(a+j); ad[a+j].append(i)
    return ad
def code(ad,v,p,mk): return '('+mk.get(v,'')+''.join(sorted(code(ad,w,v,mk) for w in ad[v] if w!=p))+')'
def split_at(ch):
    """nodes at which the line splits: arcs of sums < m fill a full corner block, arcs of sums > m avoid it"""
    S=set(); n=len(ch)+1
    for m in range(1,n-2):
        A={i for i,_ in ch[:m]}; B={j for _,j in ch[:m]}
        if len(A)+len(B)!=m+1 or max(A)+1!=len(A) or max(B)+1!=len(B): continue
        if any(i in A or j in B for i,j in ch[m+1:]): continue
        S.add(('A',ch[m][0])); S.add(('B',ch[m][1]))
    return S
def run(n,cap):
    tot=rig=never=0; ex=[]
    for a in range(1,n//2+1):
        b=n-a; L=lines(a,b,cap); ix={c:k for k,c in enumerate(L)}; AD=[nb(c,a) for c in L]
        J=[[ix[d] for s in range(n-1) for i in range(a) if 0<=s-i<b and i!=c[s][0] for d in [c[:s]+((i,s-i),)+c[s+1:]] if d in ix] for c in L]
        SP=[split_at(c) for c in L]; cor=[0,a,a-1,n-1]; Q={}
        for r in range(n):
            nr={k for k in range(len(L)) if len(AD[k][r])<=2 and (any(v!=r and len(AD[k][v])==1 for v in cor) or (('A',r) if r<a else ('B',r-a)) in SP[k])}
            D={k:0 for k in nr}; q=list(nr)
            for x in q:
                for y in J[x]:
                    if y not in D and len(AD[y][r])<=2: D[y]=D[x]+1; q.append(y)
            for k in range(len(L)):
                if len(AD[k][r])>2: continue
                for o in (-1,0,a):
                    for i in (-1,a-1,n-1):
                        if r in (o,i): continue
                        mk={}
                        if o>=0: mk[o]=mk.get(o,'')+'o'
                        if i>=0: mk[i]=mk.get(i,'')+'i'
                        key=(code(AD[k],r,-1,mk),r if r<a else r-a); Q.setdefault(key,[]).append((D.get(k,99),a,L[k],r,o,i))
        for key,v in Q.items():
            tot+=1; m=min(x[0] for x in v); rig+=m>0
            if m==99: never+=1; ex.append((sum(x in key[0] for x in 'oi'),key,len(v),v[0]))
    print(f"n={n} cap={cap} requests {tot} rigid {rig} never {never}"); ex.sort(key=lambda e:(e[0],e[2],str(e[1])))
    for e in ex[:6]: print("  ",e)
if __name__=='__main__': run(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 3)
