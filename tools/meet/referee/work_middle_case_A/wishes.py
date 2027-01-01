"""Section 2 of middle_case.md against every wish of opening_B.md (sections 3 to 9), supplies and the finish; then the rows of section 8.
Constants of the page; only the opening's K is capped at 1000 (the true K makes l larger, and l*log g then dominates even more). Logarithms base 10 are kept as exact combinations of symbols (l*log g, g*log p1, ...), so that
differences cancel exactly; the symbols' values are mpmath numbers with huge exponents. Written by referee A from the pages only."""
from mpmath import mp, mpf, log10, ceil, floor, power
mp.dps=60; val={}
class E(dict):
    def __add__(a,b):
        b=b if isinstance(b,E) else E({'1':mpf(b)}); r=E(a)
        for k,v in b.items(): r[k]=r.get(k,0)+v
        return r
    __radd__=__add__
    def __mul__(a,c): return E({k:v*c for k,v in a.items()})
    __rmul__=__mul__
    def __neg__(a): return a*-1
    def __sub__(a,b): return a+(b*-1 if isinstance(b,E) else -b)
    def __rsub__(a,b): return (-a)+b
    def v(a): return sum((c*val[k] for k,c in a.items() if c),mpf(0))
S=lambda k:E({k:mpf(1)}); l=lambda x:mpf(log10(mpf(x)))
low=lambda *a:min((x if isinstance(x,E) else E({'1':mpf(x)}) for x in a),key=lambda x:x.v())
count=0; bad={}; tight={}
def le(a,b,name):
    """a <= b, both logarithms"""
    global count; count+=1; d=(b-a).v() if isinstance(b-a,E) else b-a
    tight[name]=min(tight.get(name,d),d)
    if d<-mpf(10)**-40: bad[name]=bad.get(name,0)+1
def add(*a):   # log of a sum, from above
    return max(a,key=lambda x:x.v())+l(len(a))
runs=0
for eta in ('0.49','0.1','1e-4'):
 for leb in (0,-9,-60):                      # log beta
  for thst,d in ((None,None),(mpf(-1),120),(mpf(-300),12)):
   for step in (0,1,5):
    for route in 'ABC':
     eta_=mpf(eta); val.clear(); val['1']=mpf(1); val['eta']=l(eta_); val['b']=mpf(leb); val['t']=thst if thst is not None else mpf(0)
     eta1,b,t=S('eta'),S('b'),S('t')
     tau=low(-12+4*eta1,b-1); xi=eta1-2; gam=tau-4; thR=low(xi-l(2),gam-25)
     p1=thR-19; rho=24*thR-150; cc=lambda k:(k+1)*p1-l(40)
     dl=rho-6
     cd=None
     if d is not None:
         val['dp']=mpf(d)*p1.v(); cd=S('dp')+p1-l(40); dl=low(dl,cd-l(4000)-l(d))
     val['del']=dl.v(); dl=S('del'); c0=E({'1':mpf(-2)})
     Lv=4*ceil(16+5/(4*power(10,val['del']))); val['L']=l(Lv); L=S('L'); Lp=L+l(30); Lamv=ceil(2/power(10,val['del'])); val['Lam']=l(Lamv); Lam=S('Lam')
     g0=3*(6+2*L-c0-3*dl-eta1-b); val['g']=g0.v()*3**step; g=S('g')
     K=min(128*Lamv+1,1000); D2=l(16)+E({'g':K+1})-eta1
     val['D2']=D2.v(); ell=l(40)+l(K)+S('D2'); val['ell']=ell.v(); ell=S('ell')      # the +2 is far below the precision
     val['lg']=power(10,val['ell'])*val['g']; lg=S('lg'); val['gp']=power(10,val['g'])*p1.v()
     s1=eta1-2*lg; K1=2-s1; V=l(3)+ell+2*g; cg=S('gp')+p1-l(40)
     q={'A':E({'1':mpf(-1)}),'B':-1-L,'C':l(mpf(14)/mpf('1.1'))+Lam-ell}[route]
     al=3*dl+s1+cg+low(b,t)-9-2*g-V-K1
     om=c0+2*dl+q+al+l('0.9' if route!='C' else '0.5')
     th=eta1+dl+om-6-Lp-lg-7*g; K0=l(3)-th; runs+=1
     # ---- opening section 3
     le(l(64),L,'L>=64'); le(l(5)-dl,L,'L>=5/delta'); le(l(2)-dl,Lam,'Lambda')
     le(l(2)+6+2*L,g,'g>=2e6 L^2'); le(l(5)+4+2*L-c0-3*dl,g,'g>=5e4L^2/c0d^3'); le(4-eta1,g*(mpf(1)/3),'g^(1/3)>=1e4/eta')
     rh=eta1+g*(mpf(2)/3)-l(512); le(l(400)+Lp-dl,rh,'rho 400'); le(3+Lp-c0-3*dl,rh,'rho 1000'); le(3*(l(320)-eta1),g,'(320/eta)^3'); le(2-b,g,'100/sigma')
     le(s1,b-2,'s prime below sigma')
     if route=='B':
         le(al,low(s1,eta1-13*g)-3,'B: alpha'); le(th,al-l(4)-g,'B: theta<=alpha/4g')
         le(l(8)+al+9*g,l('0.9')+eta1,'B: centres'); le(add(l(4)+s1-g,s1-K1,s1*0+th,l(4)+al),s1-l(20),'B: unusable edges')
         le(l(10)+al+12*g,eta1-1,'B: start'); le(l(6)+al,s1-1,'B: feeders')
     if route=='A':
         le(al,eta1-l(1280)-g*(mpf(1)/3),'A: alpha'); le(th,al-l(8)-rh,'A: theta<=alpha/8rho')
         le(g*(mpf(1)/3)+add(-K1,th),eta1-l(256),'A: not fed')
     if route in 'AB':
         le(add(l(4)-g,-K1,th,l(4)+al),b-l(4),'one feeder: losses'); le(l(7)+al,b,'one feeder: 3S')
     if route=='C':
         x=eta1-l(40)-g                       # three exclusions, each against a fortieth of eta n/g
         le(s1+l(4)+lg+g,x,'C: near the root'); le(s1+l(4)+lg+4*g,x,'C: touching'); le(l(8)+th+lg+5*g,x,'C: near sites')
         le(al+l(4)+lg+10*g,x,'C: starts of paths'); le(l(2)+th,om-l('1.06'),'C: sites'); le(1+th+Lp,dl+om-l('1.06'),'C: numbers')
         le(l(2)+th,l(10)+Lam+al-l('1.1')-ell-l(50),'C: sites among offers')
     # ---- omega, E, pieces
     le(om,dl-l(40),'omega<=delta/40'); le(om,tau,'omega<=tau'); le(-K0,th-l(3)+mpf(10)**-40,'cuts')
     if thst is not None: le(th,t,'theta<=theta*')
     # ---- fit: removed nodes
     le(al+l(2)+add(V,K1),2*dl-l(4),'omitted nodes'); le(al+l(4)+g+add(V,K1),2*dl-l(4),'omitted edges')
     le(add(om,al+V+g+l(2),al+K1+l(4)),eta1-l(200),'losses <= eta/200'); le(add(om,al+V+g+l(2),al+K1+l(4)),b-l(8),'losses <= beta/8')
     if thst is not None: le(al+l(3)+add(V,K1),t-l(6),'room for the saved node')
     # ---- steps 2, 3, 4
     E1=al+g+V+l(3)
     le(add(al+l(3)+V,l(2)+g+E1,l(2)+g+om),cg,'step 3: c(g)'); le(add(al+l(3)+V,l(4)+E1),cc(2),'step 2: c(2)'); le(cg,cc(3),'c(g)<=c(3)')
     le(l(8)+E1+l('0.3')-l('0.06')-p1,4*p1-2,'step 4: lengths of steps 2,3'); le(al,l('0.05'),'alpha<=1/20')
     # ---- section 8.  N = row 2 and row 8 alone are used
     row2=9+2*lg+20*g-eta1-th-om-dl; row6=40-thR; row8=6*(4-q-al-cg-(cd if cd is not None else 0)-4*p1)
     le(2+ell-al,row2,'n: t even, S>=alpha n/2'); le(2+max(rh,g,key=lambda x:x.v())-al,row2,'n: S>=100 rho, 100 g'); le(4-dl-q-al,row2,'n: C against delta j'); le(3-om,row2,'n: C against omega H')
     le(1+K0-2*dl,row2,'n: K0'); le(lg+4*g-eta1,row2,'n: route C, +1'); le(2-th,row2,'n: theta n >= 100'); le(-3*om+3,row8,'n: H^(2/3) against omega H')
     need=max(-24*thR+l('3e12'),3*(l('1e10')-24*thR),key=lambda x:x.v())
     le(need,row6,'n: Lemma R, row 6 ALONE'); le(need,row8,'n: Lemma R, row 8')
     le(3*(20-5*p1),row8,'n: basic steps, row 8')
print(runs,"runs,",count,"comparisons; failing:",bad or "none",flush=True)
for k,v in sorted(((k,v) for k,v in tight.items() if abs(v)<10**4),key=lambda x:x[1]): print("  least margin (log10) %-34s %s"%(k,mp.nstr(v,6)))
