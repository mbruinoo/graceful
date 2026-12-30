# Counterexample-guided certificate: z3 finds a triple not yet covered; side3 gives an arrangement with cut points for it;
# the parities of those cuts and the sides of the path exceptions fix one linear system; eliminating the cuts gives a
# polyhedron of triples that certainly have the arrangement. Repeat until z3 finds nothing.
#   python3 cegar.py 000 cert_000.txt [seconds]
import sys, subprocess, time, itertools, random, z3
from cover import systems, clean, eliminate
N0=18
FIX=None
A,B,C=z3.Ints('A B C'); V={'A':A,'B':B,'C':C}
def parse(line):
    w=line.split(); k=[int(x) for x in w[1:4]]; n=sum(k); order=[int(x) for x in w[5:5+n]]; bdl=[int(x) for x in w[6+n:6+2*n]]
    it=iter(bdl); bd=[[next(it) for j in range(k[i])] for i in range(3)]
    cuts=[int(x) for x in w[7+2*n:]] if len(w)>6+2*n else []
    return (k,order,bd),cuts
def value(e,env): return sum(v*env[k] for k,v in e.items() if k!='1')+e.get('1',0)
def polyhedron(h,pl,t,cuts):
    pc=tuple(x%2 for x in cuts)
    base,alts,cutv=systems(h,pl,pc)
    env={'A':(t[0]-pl[0])//2,'B':(t[1]-pl[1])//2,'C':(t[2]-pl[2])//2}
    for i,x in enumerate(cuts): env['X%d'%i]=(x-pc[i])//2
    assert all(value(c,env)>=0 for c in base), ('point not in system',t,cuts)
    cons=list(base)
    for alt in alts:
        for choice in alt:
            if all(value(c,env)>=0 for c in choice): cons+=choice; break
        else: raise AssertionError('exception hit')
    cons=clean(cons); choice_id=None
    for order in [None]+list(itertools.permutations(cutv)):
        r=eliminate(cons,order)
        if r is not None and all(value(c,env)>=0 for c in r): return r
    return None
def witness(h,pl,t,cuts):
    """instead of eliminating: cut points that are affine in the legs, x = x0 + d.(legs - t). Exact, no loss."""
    pc=tuple(x%2 for x in cuts); base,alts,cutv=systems(h,pl,pc)
    env={'A':(t[0]-pl[0])//2,'B':(t[1]-pl[1])//2,'C':(t[2]-pl[2])//2}
    x0={v:(cuts[i]-pc[i])//2 for i,v in enumerate(cutv)}
    full=dict(env,**x0); cons=list(base)
    for alt in alts:
        for ch in alt:
            if all(value(q,full)>=0 for q in ch): cons+=ch; break
        else: raise AssertionError('exception hit')
    D=[{}, {'A':1},{'B':1},{'C':1},{'B':1,'A':-1},{'C':1,'B':-1},{'C':1,'A':-1},{'A':1,'B':1,'C':-1},{'A':2,'C':-1}]
    pts=[(env['A']+i,env['B']+j,env['C']+k) for i in (0,1,3,9) for j in (0,1,3,9) for k in (0,1,3,9)]
    best=None; score=-1
    for ds in itertools.product(D,repeat=len(cutv)):
        sub={}
        for v,d in zip(cutv,ds):
            e=dict(d); e['1']=x0[v]-value(d,env); sub[v]=e
        out=[]
        for q in cons:
            r={}
            for k,val in q.items():
                if k in sub:
                    for k2,v2 in sub[k].items(): r[k2]=r.get(k2,0)+val*v2
                else: r[k]=r.get(k,0)+val
            out.append(r)
        out=clean(out)
        if out is None: continue
        sc_=sum(all(value(q,{'A':p[0],'B':p[1],'C':p[2]})>=0 for q in out) for p in pts)
        if sc_>score and all(value(q,env)>=0 for q in out): best,score=out,sc_
    return best
def zpoly(p): return z3.And([z3.Sum([v*V[k] for k,v in c.items() if k!='1'])+c.get('1',0)>=0 for c in p])
def region(pl):
    a,b,c=2*A+pl[0],2*B+pl[1],2*C+pl[2]
    cons=[a>=N0,a<=b,b<=c] if FIX is None else [a==FIX,a<=b,b<=c]
    if FIX==2: cons.append(b>=3)          # legs 2, 2, c are the family of family22.py
    if pl==(0,0,0): cons.append(z3.Not(z3.And(a==b,b==c)))
    return (a,b,c),cons
if __name__=="__main__":
    pl=tuple(int(ch) for ch in sys.argv[1]); out=sys.argv[2]; limit=float(sys.argv[3]); rng=random.Random(5); t0=time.time()
    if len(sys.argv)>4: globals()['FIX']=int(sys.argv[4])
    (a,b,c),cons=region(pl); s=z3.Solver(); s.add(cons); used=[]; n=0; lost=0
    open(out,'w').close()
    while time.time()-t0<limit:
        if s.check()!=z3.sat: break
        m=None
        extra=[a<=N0+rng.choice([6,12,30]), c<=rng.choice([50,70,100,200])] if FIX is None else [c<=rng.choice([30,50,100])]
        if rng.random()<0.5: extra.append(b-a>=rng.choice([0,2,4,8,16]))
        if rng.random()<0.5: extra.append(c-b>=rng.choice([0,2,4,8,16]))
        if rng.random()<0.5: extra.append(c>=rng.choice([2,3])*a)
        if s.check(*extra)==z3.sat: m=s.model()
        else: s.check(); m=s.model()
        t=tuple(m.eval(x,model_completion=True).as_long() for x in (a,b,c))
        done=False
        for line in used[::-1]:       # an arrangement already used, if it works here
            o=subprocess.run(['./side3','-one',line]+[str(x) for x in t],capture_output=True,text=True,timeout=120).stdout
            if o.startswith('cuts'):
                h,_=parse(line); p=polyhedron(h,pl,t,[int(x) for x in o.split()[1:]])
                if p is not None: done=line; usedcuts=o.split()[1:]; break
        if not done:
            for maxp in (2,):
                got=subprocess.run(['./side3','-all',str(maxp)]+[str(x) for x in t],capture_output=True,text=True,timeout=300).stdout.split('\n')
                cand=[l for l in got if l.startswith('k ')]; rng.shuffle(cand); cand.sort(key=lambda l:sum(int(x) for x in l.split()[1:4]))
                for l in cand[:40]:
                    h,cuts=parse(l); p=polyhedron(h,pl,t,cuts)
                    if p is not None: done=l.split(' cuts')[0]; usedcuts=[str(x) for x in cuts]; used.append(done); break
                if not done:
                    for l in cand[:12]:
                        h,cuts=parse(l); p=witness(h,pl,t,cuts)
                        if p is not None: done=l.split(' cuts')[0]; usedcuts=[str(x) for x in cuts]; used.append(done); break
                if done: break
                if not cand:
                    # no arrangement with at most two pieces per leg: a single triple, recorded as a point (check.py
                    # labels it by a three-piece search, or lists it as one of the eleven without such a labelling)
                    done='point'; break
        if done=='point':
            s.add(z3.Not(z3.And(a==t[0],b==t[1],c==t[2]))); open(out,'a').write('point | %d %d %d |\n'%t); continue
        if not done:
            lost+=1; print("lost",t,flush=True); s.add(z3.Not(z3.And(a==t[0],b==t[1],c==t[2])))
            if lost>15: break
            continue
        s.add(z3.Not(zpoly(p))); n+=1
        with open(out,'a') as f: f.write('%s | %d %d %d | %s\n'%((done,)+t+(' '.join(usedcuts),)))
        if n%20==0: print(n,"polyhedra",len(used),"arrangements; last",t,round(time.time()-t0),flush=True)
    r=s.check()
    print("parity",sys.argv[1],"COVERED" if r==z3.unsat and not lost else "open (%s, lost %d)"%(r,lost),"polyhedra",n,"arrangements",len(used),round(time.time()-t0),flush=True)
