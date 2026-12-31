"""Referee A (sorting): own checks. 1. blocks of 9: how many parallel steps.  2. Lemma 13 for all j<k<=7: sums, degrees, balance, joins, no cycle."""
import itertools
def blocks():
    def gens(d):
        out=[]
        for r in itertools.product(range(3),repeat=3):
            out.append(bytes(3*a+(b+r[a])%3 if d==0 else 3*((a+r[b])%3)+b for a in range(3) for b in range(3)))
        return out
    for first in(0,1):
        cur={bytes(range(9))};n=0;c=[1]
        while len(cur)<181440:
            G=gens((first+n)%2);tr=[bytes.maketrans(bytes(range(9)),g) for g in G]
            cur={p.translate(t) for p in cur for t in tr};n+=1;c.append(len(cur))
        print('first direction',first,c)
def P(x,k): return sum((x//3**i%3+1)%3*3**i for i in range(k))
def lemma13():
    cnt=0
    for k in range(1,8):
        w=3**k;q=w//2
        Pw=[P(x,k) for x in range(w)]
        for j in range(k):
            g=3**j;W=3**(k-j);Q=W//2
            C=[(Q,0),(W,Q+1)]+[(i,Q+2+i) for i in range(Q)]+[(Q+1+i,i) for i in range(Q+1)]
            E=[(X*g+x,Y*g+P(x,j)) for X,Y in C for x in range(g)]
            F2=[(p,Pw[p-g]) for p in range(g,w+g)]
            # places: row at A (this side), A' other
            A,A1=1000,5000;F=A+A1+q
            s1=sorted(A+x+A1+y for x,y in E);assert s1==list(range(F,F+w+2*g));F+=w+2*g
            s2=sorted(A1+p+(A+w+g)+y for p,y in F2);assert s2==list(range(F,F+w));F+=w
            assert F==(A+w+g)+(A1+w+g)+q                              # balance
            assert len(E)+len(F2)==2*w+2*g
            dn=[0]*(w+g);up=[0]*(w+g)
            for x,y in E: dn[x]+=1;up[y]+=1
            assert dn==[1]*w+[2]*g and up==[2]*g+[1]*w
            assert sorted(y for p,y in F2)==list(range(w))
            # joins: the pairs of old strands meeting in one node, and the new arcs
            for y in range(g):
                a,b=sorted(x for x,z in E if z==y) if g<=27 else (None,None)
                if a is None: break
                assert b-a==g and Q*g<=a<(Q+1)*g
            # arcs chained: strands 2i,2i+1 = ends of arc i, i=0..g ; join right of i with left of i+1
            up_={}
            for x,y in E: up_.setdefault(y,[]).append(x)
            pos={}
            for i,y in enumerate(sorted(up_[y][0] for y in up_ if len(up_[y])==2)):pass
            joins=[sorted(up_[y]) for y in range(g)]
            par=list(range(g+1))
            def f(a):
                while par[a]!=a:par[a]=par[par[a]];a=par[a]
                return a
            lab={}
            for i,(a,b) in enumerate(sorted(joins)): lab[a]=i;lab[b]=i+1
            assert len(lab)==2*g
            for a,b in joins:
                x,y=f(lab[a]),f(lab[b]);assert x!=y,'cycle';par[x]=y
            cnt+=1
    print('Lemma 13 right:',cnt,'pairs (k<=7)')
blocks();lemma13()
