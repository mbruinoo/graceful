"""Reader B, INNER: writes the size certificates to a file. The search and the linear programs are referee A's (tools/meet/referee/inner4_A/cert.py, imported);
nothing here is trusted: verify.py reads the file and checks it with rows of its own. Only addition: the search tree and the exact multipliers are kept.
usage: gen.py T UP N0MIN SECONDS OUT.gz     (UP = 0: no end)"""
import sys,os,time,json,gzip
out=sys.argv.pop(5); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../tools/meet/referee/inner4_A'))
import cert; from cert import Q,flint,np,sub,stretch,P0
def fr(q): return str(q)
class Rec(cert.Prob):
    def __init__(s,hyp,opts,chains,cross=()):
        super().__init__(hyp,opts,chains,cross); s.lab={}; s.opts=opts; s.rev={i:k for k,i in s.ix.items()}
        for i,h in enumerate(s.hyp): s.lab[id(h)]=['b',i]
        s.crow=[]
        for a,b,rw in s.cross:
            for w,h in enumerate(rw): s.lab[id(h)]=['x',s.rev[a],s.rev[b],w]; s.crow.append(h)
    def pr(s,c,i,j):
        r=super().pr(c,i,j); ch=s.chains[c][0]
        for w,h in enumerate(r): s.lab[id(h)]=['p','v' if i<0 else ch[i][0],'end' if j is None else ch[j][0],w,c]
        return r
    def exact(s,H,F,y,cols):
        """cert.Prob.exact, returning the multipliers"""
        rows=[(a,c) for a,c in H]+[({k:-v for k,v in a.items()},-c) for a,c in F]; sup=[i for i in range(len(rows)) if y[i]>1e-11]
        def test(w):
            if min(w)<0: return None
            co={}; k=Q(0)
            for i,wi in zip(sup,w):
                k+=wi*rows[i][1]
                for v,c in rows[i][0].items(): co[v]=co.get(v,0)+wi*c
            return [(i,w_) for i,w_ in zip(sup,w) if w_] if k<0 and all(c<=0 for c in co.values()) else None
        red={}
        for i in sup:
            for v,c in rows[i][0].items(): red[v]=red.get(v,0.)+y[i]*float(c)
        tight=[v for v,c in red.items() if abs(c)<1e-9]; n=len(sup); y0=[Q(float(y[i])).limit_denominator(10**7) for i in sup]
        if tight:
            A=flint.fmpq_mat([[flint.fmpq(rows[i][0][v].numerator,rows[i][0][v].denominator) if v in rows[i][0] else flint.fmpq(0) for i in sup] for v in tight]); R,rk=A.rref(); w=list(y0); piv=[next(j for j in range(n) if R[r,j]!=0) for r in range(rk)]; ps=set(piv)
            for r,j in enumerate(piv):
                sm=flint.fmpq(0)
                for k in range(n):
                    if k not in ps and R[r,k]!=0: sm-=R[r,k]*flint.fmpq(w[k].numerator,w[k].denominator)
                w[j]=Q(int(sm.p),int(sm.q))
            y0=w
        got=test(y0)
        if got is None: return None
        h=len(H); return [s.lab[id(H[i])]+[fr(x)] for i,x in got if i<h],[[i-h,fr(x)] for i,x in got if i>=h]
    def run(s,lim):
        """cert.Prob.run with the tree recorded: node = ['o', option, children] or ['l', hypotheses, failed]"""
        t0=time.time(); s.tree=[None]; stack=[(0,(),frozenset())]; cutv={s.ix[q[0]] for ch,_ in s.chains for q in ch}; s.usedopt=set()
        while stack:
            if time.time()-t0>lim: return 'TIME'
            me,br,extra=stack.pop(); F=[s.fr[i] for i in br]; named=({k for a,_ in F for k in a}&cutv)|extra; H=s.rows(named); r=s.solve(H,F,False); el=False
            if r is None: el=True; r=s.solve(H,F,True)
            rho,x,y,cols=r
            if rho>1e-7:
                e=s.exact(H,F,y,cols)
                if e is None: s.weak+=1; return 'NOTEXACT %g'%rho
                s.tree[me]=['l',e[0],[[br[i],w] for i,w in e[1]]]; s.leaves+=1; s.least=min(s.least,rho); continue
            if el: return 'ODD'
            xx=s.values(x,named); val=np.minimum.reduceat(s.M@xx+s.k,s.st[:-1]); j=int(val.argmax())
            if val[j]<=1e-7:
                new=frozenset(int(q) for i in np.argsort(-val)[:5] for q in s.M[s.st[i]:s.st[i+1]].indices if int(q) in cutv)|extra
                if new-named: stack.append((me,br,new)); continue
                return 'STUCK %.4f'%val[j]
            s.usedopt.add(j); ch=[]
            for i in range(s.st[j],s.st[j+1]): ch.append(len(s.tree)); s.tree.append(None); stack.append((ch[-1],br+(i,),extra))
            s.tree[me]=['o',j,ch]
        return 'CLOSED'
cert.Prob=Rec
def job(j):
    t0=time.time(); p=cert.slab(*j[1:]) if j[0]=='s' else cert.both(*j[1:]); r=p.run(cert.LIM); txt=None
    if r=='CLOSED':
        rows={i:[{p.rev[k]:fr(c) for k,c in p.fr[i][0].items()},fr(p.fr[i][1])] for o in p.usedopt for i in range(p.st[o],p.st[o+1])}
        txt=json.dumps({'region':[j[0]]+[None if q is None else str(q) for q in j[1:]],'T':cert.T,'UP':cert.UP,'NMIN':cert.NMIN,'options':{o:[p.names[o],p.st[o]] for o in p.usedopt},'rows':rows,'tree':p.tree},separators=(',',':'))
    return j,r,p.nlp,p.leaves,txt
if __name__=='__main__':
    import concurrent.futures as cf
    r=[(Q(19,20),Q(1)),(Q(1),Q(19,10)),(Q(19,10),None)]; todo=[('s',20,k) for k in range(19)]+[('b',)+a+b for a in r for b in r if a[0]>=1 or b[0]>=1]; t0=time.time(); tot=lv=op=n=0
    with cf.ProcessPoolExecutor(int(os.environ.get('P','4'))) as ex, gzip.open(out,'wt',compresslevel=3) as f:
        run={ex.submit(job,j) for j in todo}
        while run:
            done,run=cf.wait(run,return_when=cf.FIRST_COMPLETED)
            for d in done:
                j,res,k,l,txt=d.result(); tot+=k
                if res=='CLOSED': lv+=l; n+=1; f.write(txt+'\n')
                else:
                    h=cert.halves(j)
                    if h and not res.startswith('NOTEXACT'): run|={ex.submit(job,q) for q in h}
                    else: op+=1; print('OPEN',j,res,flush=True)
    print('t %d to %s, n >= %d: %d programs, %d leaves in %d regions, %s, %.0f s'%(cert.T,cert.UP or 'no end',cert.NMIN,tot,lv,n,'ALL CLOSED' if not op else '%d OPEN'%op,time.time()-t0),flush=True)
