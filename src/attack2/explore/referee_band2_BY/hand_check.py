# Arithmetic check of hand examples. Own code: explicit placement, gap chosen by moves.
import sys
def run(p,q,word,verbose=True):
    # star: c=0, leaves 1..p+q ; vertices named by label at creation
    m=p+q
    edges=[(0,j) for j in range(1,m+1)]   # edges as pairs of labels
    g=p+1; y=0; x=0; n=0
    # recompute r from crossing set
    def cross(edges,g): return sorted(b-a for a,b in edges if a<g<=b)
    def getr(edges,m,g):
        c=cross(edges,g); r=(c[0] if c else m+1)
        assert c==list(range(r,m+1)),("not usable",g,c,m)
        return r
    trace=[]
    for mv in word:
        m=len(edges); r=getr(edges,m,g)
        b=g-r; t=r-x
        trace.append((mv,g,r,b,t))
        if mv in 'H+H-'.split() or mv[0]=='H':
            recv=g+r-1   # old label of right receiver
            assert 1<=t<=q, ("H not on block",t)
        else:
            recv=g-r
            assert 1<=b<=p, ("V not on bottom",b)
        sh=lambda l: l+1 if l>=g else l
        edges=[tuple(sorted((sh(a),sh(b_)))) for a,b_ in edges]
        edges.append(tuple(sorted((g,sh(recv)))))
        if mv=='H+': g+=1;y+=1
        elif mv=='H-': x+=1
        elif mv=='V+': x+=1
        elif mv=='V-': g+=1;y+=1
        n+=1
        L=sorted(b-a for a,b in edges)
        assert L==list(range(1,len(edges)+1)),("not graceful",mv,L)
    if verbose:
        for tr in trace: print(tr)
    return edges,trace
def tree(edges):
    from collections import defaultdict
    d=defaultdict(list)
    for a,b in edges: d[a].append(b); d[b].append(a)
    return d
def parse(s): return s.replace(' ','').replace('|','')
def toks(s):
    s=parse(s); return [s[i:i+2] for i in range(0,len(s),2)]
def show(name,p,q,w):
    print('==',name); e,_=run(p,q,toks(w),verbose=True)
    d=tree(e); c=d[0]
    print('final edges',sorted(e))
    print('centre nbrs',sorted(c),'their leaf counts',[(v,len(d[v])-1) for v in sorted(c)])
# example 1: beta=1, arms odd 1, even A=2 (row1), S=2 (col1): p=1 q=3, word H+ V+ H+ H- V+
show('ex1',1,3,'H+V+H+H-V+')
# example 2: gadget, beta=1, A=4 F=4 G=2: p=1 q=3
show('ex2',1,3,'H+H-H+V-H+H-V+V-V+H+')
# example 3: k=1, s=3, beta=1: p=0 q=2
show('ex3',0,2,'H+H-H+')
def edgestr(e): return ' '.join(f'{a}-{b}' for a,b in sorted(e))
print('---- text examples')
for nm,p,q,w,claim in [
 ('a',1,3,'H+V-V+V+H+H-','0-1 0-8 0-9 0-10 1-3 1-6 1-7 2-9 4-8 5-8'),
 ('b',1,3,'H+V-H+H-V+H+','0-1 0-8 0-9 0-10 1-3 1-6 2-9 4-10 5-9 7-10'),
 ('c',2,3,'H+H-H+V-V+V+H+H-H+V-V+V+','0-1 0-2 0-15 0-16 0-17 1-5 1-12 1-13 2-8 2-9 2-10 3-17 4-17 6-16 7-16 11-16 14-17'),
 ('d',2,4,'H+V+H+H-H+H-V+H+H-H+V-V+','0-1 0-2 0-15 0-16 0-17 0-18 1-11 1-14 2-8 2-9 3-17 4-16 5-16 6-15 7-15 10-15 12-16 13-16'),
 ('e',0,3,'H+H-H+H-H+','0-6 0-7 0-8 1-6 2-6 3-6 4-6 5-6'),
 ('f',1,2,'H+V-V+H+','0-1 0-6 0-7 1-3 1-5 2-7 4-7')]:
    e,_=run(p,q,toks(w),verbose=False)
    ok = sorted(tuple(map(int,s.split('-'))) for s in claim.split())==sorted(e)
    print(nm,'graceful, edges match text:',ok)
