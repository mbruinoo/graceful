# Checks of the three-leg theorem (THREELEGS.md).
#   python3 check.py cover           z3: the certificate cert/*.txt covers every 18 <= a <= b <= c (not all equal even)
#   python3 check.py short           z3: cert/short/*.txt covers every a <= b <= c with a <= 17, but for listed single
#                                    triples, equal even legs, and legs 2, 2, c
#   python3 check.py build N amax    N random triples: arrangement from the certificate, cut points by side3, labelling
#                                    built and checked from the definition
import sys, subprocess, random, time, z3
from cegar import parse, polyhedron, witness, zpoly, region
import itertools
from verify6 import path_places, graceful

def lines(p): return [l for l in open('cert/%s.txt'%p).read().split('\n') if l]
def cover():
    ok=True
    for pl in itertools.product((0,1),repeat=3):
        p=''.join(map(str,pl)); (a,b,c),cons=region(pl); s=z3.Solver(); s.add(cons); n=0
        for l in lines(p):
            arr,t,cuts=[x.strip() for x in l.split('|')]
            h,_=parse(arr); t=tuple(map(int,t.split())); cuts=list(map(int,cuts.split()))
            poly=polyhedron(h,pl,t,cuts) or witness(h,pl,t,cuts)
            assert poly is not None,l
            s.add(z3.Not(zpoly(poly))); n+=1
        r=s.check(); ok&= r==z3.unsat
        print("parities",p,n,"polyhedra:","covered" if r==z3.unsat else r,flush=True)
    print("ALL COVERED" if ok else "GAPS")

def short():
    """the same for a shortest leg a = 1..17 (cert/short/a-parities.txt). Lines "point | a b c |" are single triples
    that the file leaves out; points.py deals with each of them."""
    import cegar
    ok=True; n=0; points=set()
    for a in range(1,18):
        cegar.FIX=a
        for q in itertools.product((0,1),repeat=2):
            pl=(a%2,)+q; (A_,b,c),cons=cegar.region(pl); s=z3.Solver(); s.add(cons)
            for l in open('cert/short/%d-%d%d%d.txt'%((a,)+pl)).read().split('\n'):
                if not l: continue
                arr,t,cuts=[x.strip() for x in l.split('|')]; t=tuple(map(int,t.split()))
                if arr=='point': points.add(t); s.add(z3.Not(z3.And(A_==t[0],b==t[1],c==t[2]))); continue
                h,_=parse(arr); cuts=list(map(int,cuts.split()))
                # both ways of removing the cut points are exact on what they keep; take whatever either one gives
                got=[p for p in (polyhedron(h,pl,t,cuts),witness(h,pl,t,cuts)) if p is not None]
                assert got,l
                for p in got: s.add(z3.Not(zpoly(p)))
                n+=1
            r=s.check(); ok&= r==z3.unsat
            if r!=z3.unsat: print("a =",a,pl,r,s.model() if r==z3.sat else '')
        print("a =",a,"done",flush=True)
    print("ALL COVERED" if ok else "GAPS",n,"polyhedra,",len(points),"single triples left to points.py")

def build(h,cuts,a,b,c):
    """the labelling of S(a,b,c) from an arrangement and its cut points; checked from the definition"""
    k,order,bd=h; L=(a,b,c); it=iter(cuts); piece={}
    for i in range(3):
        prev=0
        for j in range(k[i]):
            e=L[i] if j==k[i]-1 else next(it); piece[(i,j)]=(prev+1,e-prev); prev=e
    below={}; t=[0,0]; M=[]
    for x in order:
        key=(x//10,x%10); st,n=piece[key]; c0=(st+n-1)//2-(st-1)//2
        below[key]=t[:]; t=[t[0]+c0,t[1]+n-c0]; M.append(sum(t))
    place={}; H=t[0]; centre=H
    for i in range(3):
        P=M[bd[i][0]]-1-H
        for j in range(k[i]):
            st,n=piece[(i,j)]; x=P-below[(i,j)][st%2]; seq=path_places(n,x); assert seq,('path',n,x)
            for v in range(n): place[(i,st+v)]=below[(i,j)][(st+v)%2]+seq[v]
            if j+1<k[i]: P=M[bd[i][j+1]]-1-place[(i,st+n-1)]
    N=1+a+b+c
    f={key:(P if key[1]%2==0 else N-1-P) for key,P in place.items()}; f['u']=centre
    edges=[((i,j-1) if j>1 else 'u',(i,j)) for i in range(3) for j in range(1,L[i]+1)]
    assert graceful(edges,f),(a,b,c)
    low=[x for key,x in f.items() if key=='u' or key[1]%2==0]
    assert sorted(low)==list(range(len(low))) and f['u']==max(low)      # alpha, centre at the end of its half
    return f, centre

if __name__=="__main__":
    if sys.argv[1]=='cover': cover()
    elif sys.argv[1]=='short': short()
    else:
        N,amax=int(sys.argv[2]),int(sys.argv[3]); rng=random.Random(1); done=0; big=0; t0=time.time()
        arr={}
        for pl in itertools.product((0,1),repeat=3):
            arr[pl]=list(dict.fromkeys(l.split('|')[0].strip() for l in lines(''.join(map(str,pl)))))
        while done<N and time.time()-t0<float(sys.argv[4]):
            a=rng.randint(18,amax)
            b=rng.choice([a,a+1,a+2,2*a,3*a,rng.randint(a,2*a),rng.randint(a,8*amax)])
            c=rng.choice([b,b+1,b+2,2*b,2*b+1,a+b,a+b+1,rng.randint(b,b+2*a),rng.randint(b,b+10*amax)])
            if 1+a+b+c>1300: continue
            if a==b==c and a%2==0: continue
            for line in arr[(a%2,b%2,c%2)]:
                o=subprocess.run(['./side3','-one',line,str(a),str(b),str(c)],capture_output=True,text=True,timeout=100).stdout
                if o.startswith('cuts'): break
            else: raise SystemExit("no arrangement of the certificate for %d %d %d"%(a,b,c))
            build(parse(line)[0],[int(x) for x in o.split()[1:]],a,b,c); done+=1; big=max(big,1+a+b+c)
        print("labelled and checked",done,"spiders, largest",big,"nodes")
