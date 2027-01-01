"""Reader B, contacts. Every numerical inequality of contacts_B.md with the page's own constants, and the order of the constants.
Logs are used where numbers are far too small for floats."""
import math, itertools
L=math.log
def le(a,b,what): assert a<=b+1e-9*abs(b),(what,a,b)
# --- Lemma Q -------------------------------------------------------------------------------------
n=0; worst=0
for K,e,C0,lam,b in itertools.product((1,2,3,8,20,100),(1,.1,1e-3,1e-6),(1,5,1e3),(1,.3,1e-3,1e-9),(1,7,1e6)):
    s=e/(20*K*(C0+2)); m=math.ceil(L(1/s)/s)
    lc=2*(L(e)+(2*K+2)*L(s)-L(100*K*(C0+2)))                # log c
    lk=lc+(K+2)*L(lam)-2*L(b)                               # log kappa
    lk1=lk-K*L(s*lam)-2*K*L(s)                              # log of the pair load in the rounds
    le(s,1/(4*K),'s'); le((1-s)**(-K),1.65,'inverse chance'); le(m+1,s**-2,'rounds')
    le(-K*m*math.log1p(-s),-2*K*L(s),'growth'); le(m*math.log1p(-s),L(s),'decay')
    k1=math.exp(max(lk1,-700)); eps=2*K*k1
    le(4*K*k1,1,'4Kk'); le(8*s*K*K*k1,eps,'eps'); le(eps,s/4,'eps vs s'); le((1+eps)**m,1.1,'eps over m')
    lN=L(C0+2/lam)                                          # objects / H
    start=2*math.exp(lN+.5*(L(K*b*b)+lk-K*L(s*lam)))
    rounds=2*m*math.exp(lN)*3*math.exp(.5*(L(K)+lk1))
    shared=math.exp(lN+2*L(b)+lk)
    mean=2*m*eps*C0
    rare=(C0+2)*s; coll=4*K*C0*s; left=1.1*C0*s
    tot=start+rounds+shared+mean+rare+coll+left
    le(start+rounds,.07*e,'excess'); le(shared,.01*e,'shared'); le(mean,.01*e,'mean'); le(tot,.5*e,'total'); worst=max(worst,tot/e); n+=1
print('Lemma Q: %d choices of (K, e, C0, lambda, b), all inequalities hold; largest total error %.2f e'%(n,worst))
# --- omega per route (C2), two independent ways ------------------------------------------------------
n=0; tight=0; small=0
for eta,d,c0 in itertools.product((.49,.1,.001),(.5,.01,1e-4),(.9,.01,1e-5)):
    Lp=4*math.ceil(max(64,5/d)/4); Lam=30*Lp
    for al in (1e-3,1e-9):
        HS=(1-al)/al                                        # H/S at least
        q=1/10; om=.9*c0*d*d*q*al; rho=1000*Lam/(c0*d**3)
        le(15/rho,om*HS,'A sites'); le(75*Lam/rho,d*om*HS,'A numbers'); tight=max(tight,75*Lam/rho/(d*om*HS))
        q=1/(10*Lp); om=.9*c0*d*d*q*al; g=5e4*Lp**2/(c0*d**3)
        le(27/g,om*HS,'B sites'); le(4050*Lp/g,d*om*HS,'B numbers'); tight=max(tight,4050*Lp/g/(d*om*HS))
        # the least q over ALL routes instead (route C has q = 14 Lambda/(1.1 l), l >= 40 (128 Lambda+1) g): fails in A and B
        La=math.ceil(2/d); qC=14*La/(1.1*40*(128*La+1)*g); small+=4050*Lp/g>d*.9*c0*d*d*qC*al*HS
        # second way: c0/20 in the lemma and Q <= 6 q S; in all routes omega H >= 0.49 c0 d^2 q S
        le(6/20,.5*(1-al),'second way')
        n+=1
for Lp,S in itertools.product((64,200,10**4),(10**9,10**12)):
    le(S/5+1,6*S/10,'Q in A'); le(S/(5*Lp)+2,6*S/(10*Lp),'Q in B')
for La,l in ((4,10**5),(200,10**7)):
    for t in (2,1000): le(64*La*t,6*14*La/(1.1*l)*(l-1)*t,'Q in C'); le(14*La/(1.1*l)*1.1*l*t,19*La*t-4.4*t,'q in C')
print('omega: %d choices: routes A, B keep sites <= omega H and numbers <= delta omega H (at most %.3f of the room); with the least q of all routes B fails in %d; second way holds'%(n,tight,small))
# --- Lemma C ------------------------------------------------------------------------------------------
n=0
for eta in (.499,.2,.01,1e-4):
    d0=320/eta; tau=min(eta**4/1e12,eta**2/6400); xi=eta/100; dl=eta/1000
    le((1+eta/4)*(1-.9*eta),1,'intervals'); le((1-.98*eta)/(1-.05*eta),1-.9*eta,'contacts')
    le((1+1.6e9*tau/eta**3)*(1+20*dl)/(1-4*xi),1+eta/4,'b/a')
    le(eta/2000+eta/20000+tau,eta/600,'windows, many hubs'); le(d0*eta**2/6400,eta/20*(1+1e-9),'leaves')
    assert (1-(d0+1)/(2*d0))*.75>.367
    for om,K0 in ((eta/1000,10),(1e-7,10**5)):
        nu=om/(40*K0); I=math.ceil(40*K0/om)
        le(2/I*K0,om/20,'ladder nodes'); le(2/I*(2*K0-1),om/10,'ladder edges'); le(3*K0*nu,om/10,'borders')
        for Lam,lam,b0 in ((2000,.01,1),(1e6,1e-8,50)):
            W=math.ceil(320*Lam/(lam*nu)); le(2*80*Lam/lam/W,nu/2,'borders')
            le(W*(2+1/lam)+1,1000*b0*Lam/(lam**2*nu),'block choice'); le(3*b0*(1+2/lam)+1,1000*b0*Lam/(lam**2*nu),'mark')
            n+=1
print('Lemma C: %d choices: intervals, borders, ladder, shared tests, windows'%n)
# --- order --------------------------------------------------------------------------------------------------
base={'tau':'eta beta?','gamma':'tau','xi':'eta tau','rho':'gamma xi','b0':'gamma xi','C0':'gamma xi','C2':'tau xi','c3':'rho b0','cd':'d? rho b0',
 'c_0':'rho c3 cd','delta':'eta xi rho c3 cd c_0','Lam':'delta','g0':'eta delta c_0 Lam beta?','g':'eta g0','l':'eta g Lam','K1':'eta g l','cg':'g rho b0',
 'q':'Lam l','alpha':'eta g l K1 cg q beta? theta*?','omega':'c_0 delta q alpha','theta':'alpha q omega g delta Lam','Dstar':'theta','K0':'theta',
 'K':'K0','nu':'omega K0','e':'omega K0 rho','s':'K e C0','c':'K e C0 s','c1':'c nu b0 Lam C2','I':'omega K0','lam0':'eta beta?','lamI':'lam0 c1 K I'}
def run(given):
    known=set(given)
    for k,v in base.items():
        for x in v.split():
            if x.endswith('?'): continue                     # an input of some lists only
            assert x in known,(k,x)
        known.add(k)
run({'eta'}); run({'eta','beta'}); run({'eta','theta*','d'}); run({'eta','theta*','d','beta'})
print('order: each of the %d constants uses earlier ones only, in all four lists'%len(base))
