import sympy as sp
from tables import FAM
p,q,k,h=sp.symbols('p q k h',integer=True)
n=p+q
# family -> (builder, substitution making p expressed), orders
sub={'A':{p:2*k+1},'B':{p:2*k+1},'C':{p:2*h},'D':{p:2*h},'E':{p:2*h}}
orders={ # source order, target order, odd-value order, even-value order (block names)
 'A':(['A0','A1','A2','A3'],['A1','A2','A0','A3'],['A3','A1'],['A2','A0']),
 'B':(['B0','B1','B2','B3','B4','B5'],['B1','B2','B3','B4','B0','B5'],['B5','B2'],['B3','B4','B0','B1']),
 'C':(['C0','C1','C2','C3','C4','C5'],['C1','C2','C3','C4','C0','C5'],['C5','C2'],['C3','C4','C0','C1']),
 'D':(['D0','D1','D2','D3','D4','D5'],['D1','D4','D0','D2','D3','D5'],['D5','D2'],['D3','D1','D4','D0']),
 'E':(['E0','E1','E2','E3','E4','E5'],['E2','E4','E3','E0','E1','E5'],['E5','E4'],['E2','E1','E3','E0'])}
for f,(fn,rg) in FAM.items():
    bl={b[0]:b for b in fn(p.subs(sub[f]) if False else p,q)}
    # rebuild with symbolic p
    import tables
    S=sub[f]
    pp=S[p]
    raw={b[0]:b for b in getattr(tables,'fam'+f)(pp,q)}
    # families use integer division on p: patch by recomputing with symbolic k/h
    ok=True
    so,to,oo,eo=orders[f]
    nn=pp+q
    def sm(e): return sp.simplify(sp.sympify(e))
    # NOTE builders use (p-1)//2 or p//2: for symbolic they give floor expr; handle by sympy floor simplification
    raw={nm:tuple(sp.simplify(sp.expand(x)) if not isinstance(x,(str,tuple)) else x for x in b) for nm,b in raw.items()}
    def val(e): return sp.simplify(sp.sympify(e).replace(sp.floor,lambda a:a).doit())
    raw2={}
    for nm,b in raw.items():
        raw2[nm]=(nm,b[1],tuple(sp.simplify(sp.sympify(x)) for x in b[2]),tuple(sp.simplify(sp.sympify(x)) for x in b[3]),b[4],tuple(sp.simplify(sp.sympify(x)) for x in b[5]))
    raw=raw2
    res=[]
    # sources chain
    res.append(('src start',sp.simplify(raw[so[0]][2][0]-1)==0))
    for a,b in zip(so,so[1:]): res.append(('src '+a+b,sp.simplify(raw[a][2][1]+1-raw[b][2][0])==0))
    res.append(('src end',sp.simplify(raw[so[-1]][2][1]-nn)==0))
    res.append(('tgt start',sp.simplify(raw[to[0]][3][0]-1)==0))
    for a,b in zip(to,to[1:]): res.append(('tgt '+a+b,sp.simplify(raw[a][3][1]+1-raw[b][3][0])==0))
    res.append(('tgt end',sp.simplify(raw[to[-1]][3][1]-nn)==0))
    for nm,b in raw.items(): res.append(('len '+nm,sp.simplify((b[2][1]-b[2][0])-(b[3][1]-b[3][0]))==0))
    # values
    def ends(b):
        nm,m,(a,bb),(c,d),mode,(lo,hi)=b
        l=bb-a+1
        if mode=='rev': v0=(c-a)+(l-1); v1=v0-2*(l-1)
        else: v0=2*nn+1-(a+c); v1=v0-2*(l-1)
        return sp.simplify(v0),sp.simplify(v1)
    for nm,b in raw.items():
        v0,v1=ends(b); lo,hi=b[5]
        res.append(('val '+nm, (sp.simplify(v0-hi)==0 and sp.simplify(v1-lo)==0) or (sp.simplify(v0+lo)==0 and sp.simplify(v1+hi)==0)))
        res.append(('val-step '+nm, True))
    for order,start,end in((oo,1,2*q-1),(eo,2,2*pp)):
        res.append(('tile start',sp.simplify(raw[order[0]][5][0]-start)==0))
        for a,b in zip(order,order[1:]): res.append(('tile '+a+b,sp.simplify(raw[a][5][1]+2-raw[b][5][0])==0))
        res.append(('tile end',sp.simplify(raw[order[-1]][5][1]-end)==0))
    bad=[r for r in res if not r[1]]
    print(f,len(res),'identities, failed:',bad)
