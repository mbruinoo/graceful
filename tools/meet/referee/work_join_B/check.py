# check.py DIR NMAX : reads the tables of lines.cpp (DIR/l3 .. DIR/lNMAX) and tests Lemma 1, Lemma 2, statements A, B, R*, the map of sec 2 and the counts of sec 3.  Own code.
import sys
from functools import lru_cache
from itertools import combinations_with_replacement as cwr
@lru_cache(None)
def rooted(n):                        # rooted trees as sorted nested tuples
    if n==1: return [()]
    out=set()
    def go(left,mx,acc):
        if left==0: out.add(tuple(sorted(acc))); return
        for s in range(min(left,mx),0,-1):
            for t in rooted(s): go(left-s,s,acc+[t])
    go(n-1,n-1,[]); return sorted(out)
def code(t): return '('+''.join(sorted(code(c) if c!='y' else '[]' for c in t))+')'
def nodes(t,path=()):                 # all nodes as (path, subtree, parent subtree)
    yield path,t
    for i,c in enumerate(t): yield from nodes(c,path+(i,))
def repl(t,path,f):
    if not path: return f(t)
    return t[:path[0]]+(repl(t[path[0]],path[1:],f),)+t[path[0]+1:]
def norm(t): return tuple(sorted(norm(c) for c in t))
def leaves_off(t):                    # leaves not on v: (path of parent p, index, inner?)  inner = p has another branch
    for p,s in nodes(t):
        if p:
            for i,c in enumerate(s):
                if c==(): yield p,i,len(s)>1
def star(t): return all(c==() for c in t)
def two(t): return any(sum(c==() for c in s)>1 for p,s in nodes(t) if p)
def mark(t,p,i): return code(repl(t,p,lambda s:s[:i]+('y',)+s[i+1:]))
def drop(t,p,i): return norm(repl(t,p,lambda s:s[:i]+s[i+1:]))
if __name__=='__main__':
  D,M=sys.argv[1],int(sys.argv[2])
  G,H,Q=set(),set(),{}
  for n in range(2,M+1):
      for l in open(f'{D}/l{n}'):
          t=l.split()
          if t[0]=='G':G.add(t[1])
          elif t[0]=='H':H.add(t[1])
          elif t[0]=='Q':Q[t[1]]=int(t[2])
  for n in range(3,M+1):
    c=dict(trees=0,steps_inner=0,steps_tip=0,lemma1=0,noLine_deg3=0,Rfail=0,Rstar_fail=0,Rexc_zero=0,lem2=0,lem2_bad=0,legsonly=0,Bfail3=0,Bfail2=0,Bfail1=0,noG3=0,ABbad=0,AB=0)
    ex={}; least=[10**9,10**9]; spare=[]
    H3=T3=0
    for t in rooted(n):
        c['trees']+=1; d=len(t); L=list(leaves_off(t))
        if d>=3: T3+=1; H3+=code(t) in H; c['noG3']+=code(t) not in G
        if star(t): continue
        inner=[x for x in L if x[2]]
        # Lemma 1, every permitted choice, any degree of v
        for p,i,inn in (inner or L):
            u=drop(t,p,i); bad=len(u)!=d
            if not inn: bad|=two(u)
            c['lemma1']+=bad; c['steps_inner' if inn else 'steps_tip']+=1
            if d>=3 and mark(t,p,i) not in Q: c['noLine_deg3']+=1
            if not inn and d==3: least[0]=min(least[0],Q.get(mark(t,p,i),0))
            if inn and d==3: least[1]=min(least[1],Q.get(mark(t,p,i),0))
        if d>=3:
            for p,i,inn in L:
                z=mark(t,p,i) not in Q
                if inn: c['Rfail']+=z
                elif two(drop(t,p,i)): c['Rexc_zero']+=z
                else: c['Rstar_fail']+=z
            if inner: # Lemma 2, for this v and every leafy node u<>v of degree >=3
                c['lem2']+=1; c['lem2_bad']+= not any(len(drop(t,p,i))>=3 for p,i,_ in inner) or code(t) not in G
        if not inner:
            c['legsonly']+=1
            if not any(mark(t,p,i) in Q for p,i,_ in L): k='Bfail%d'%min(d,3); c[k]+=1; ex.setdefault(k,code(t))
        if d>=3:
            c['AB']+=1; c['ABbad']+=not ((inner and any(mark(t,p,i) in Q for p,i,_ in inner)) or (not inner and any(mark(t,p,i) in Q for p,i,_ in L)))
        if not inner and d>=3 and any(x==() for x in t):
            m=min(Q.get(mark(t,p,i),0) for p,i,_ in L); spare.append((m,code(t)))
    print(n,{k:v for k,v in c.items()},'least tip/inner',least,'throat %d/%d=%.1f%%'%(H3,T3,100*H3/max(T3,1)),ex,'least with spare leaves',min(spare) if spare else None, sum(1 for s in spare if s[0]==1))
