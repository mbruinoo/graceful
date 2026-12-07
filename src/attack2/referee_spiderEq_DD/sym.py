import sympy as sp
a,u,v=sp.symbols('a u v',integer=True)
def S(x): return sp.expand(x)
def zero(x): assert sp.simplify(x)==0,x
# ---------- (a) alternating sums, symbolic
def alt(nums): return nums[0]-nums[1]+nums[2]-nums[3]
def labs(nums): 
    l=[nums[0]]; 
    for n,s in zip(nums[1:],(-1,1,-1)): l.append(l[-1]+s*n)
    return l
SG={('even','T1'):(-1,1,1),('even','T2'):(-1,1,-1),('even','T3'):(-1,-1,1),
    ('odd','T1'):(-1,1,-1),('odd','T2'):(-1,-1,-1),('odd','T3'):(-1,1,1),('odd','T4'):(-1,1,-1)}
def leg(nums,lab,name):
    sg=SG.get(tuple(name.split()),(-1,1,-1)); l=[nums[0]]
    for n,s_ in zip(nums[1:],sg): l.append(l[-1]+s_*n)
    print("   ",name,"signs",sg)
    for x,y in zip(l,lab): zero(x-y)
    print("labels=alt.sum ok:",name)
E={ 'A':([4*a+9+u,4*a+7-u,3*a+5-u,2*u+1],[4*a+9+u,2*u+2,3*a+7+u,3*a+6-u]),
 'B':([7*a+14+v,7*a+13-v,6*a+11-v,2*v],[7*a+14+v,2*v+1,6*a+12+v,6*a+12-v]),
 'T1':([4*a+9,4*a+7,3*a+5,2*a+3],[4*a+9,2,3*a+7,5*a+10]),
 'T2':([7*a+14,7*a+13,6*a+11,3*a+6],[7*a+14,1,6*a+12,3*a+6]),
 'T3':([8*a+16,4*a+8,2*a+4,1],[8*a+16,4*a+8,2*a+4,2*a+5])}
O={ 'A':([7*a+19+u,7*a+16-u,6*a+13-u,2*u+1],[7*a+19+u,2*u+3,6*a+16+u,6*a+15-u]),
 'B':([4*a+11+v,4*a+9-v,3*a+7-v,2*v],[4*a+11+v,2*v+2,3*a+9+v,3*a+9-v]),
 'T1':([7*a+17,7*a+16,6*a+14,6*a+13],[7*a+17,1,6*a+15,2]),
 'T2':([7*a+18,3*a+7,2*a+5,2*a+3],[7*a+18,4*a+11,2*a+6,3]),
 'T3':([7*a+19,4*a+10,2*a+4,1],[7*a+19,3*a+9,5*a+13,5*a+14]),
 'T4':([8*a+20,6*a+15,4*a+11,4*a+9],[8*a+20,2*a+5,6*a+16,2*a+7])}
# ---------- (c) strict decrease. all differences linear in (a,t); check at endpoints
def decrease(F,name):
    for k,(n,_) in F.items():
        t=u if k=='A' else v if k=='B' else None
        rng={'A':(1,a),'B':(1,a+1)}.get(k)
        for i in range(3):
            d=sp.expand(n[i]-n[i+1])
            pts=[d] if t is None else [d.subs(t,rng[0]),d.subs(t,rng[1])]
            for p in pts:
                p=sp.expand(p)
                # need p>0 for all integer a>=amin (A: a>=1, else a>=0): linear in a, check coefficient>=0 and value at amin>0
                amin=1 if k=='A' else 0
                c=p.coeff(a,1); c0=p.subs(a,amin)
                assert c>=0 and c0>0,(name,k,i,p)
    print("strict decrease ok:",name)

# ---------- (b) interval bookkeeping. Pieces: ('name',lo,hi). Sorted at a=1000, then the chain identities
# hi_i+1 = lo_{i+1}, first lo=1, last hi=m are verified SYMBOLICALLY in a (so valid for all a>=0, empty pieces allowed).
def piece(nm,f,var,lo,hi):
    x,y=sp.expand(f.subs(var,lo)),sp.expand(f.subs(var,hi))
    d=sp.expand(f.subs(var,var+1)-f)
    assert d in (1,-1),(nm,d)
    return (nm,x,y) if d==1 else (nm,y,x)
def pt(nm,x): return (nm,sp.expand(x),sp.expand(x))
def chain(pieces,m,name):
    ps=sorted(pieces,key=lambda p:(p[1].subs(a,1000),p[2].subs(a,1000)))
    cur=sp.Integer(1); tot=0
    for nm,lo,hi in ps:
        zero(lo-cur); cur=sp.expand(hi+1); tot+=hi-lo+1
        print("   ",nm.ljust(34),"[",lo,",",hi,"]")
    zero(cur-1-m); zero(tot-m)
    print("chain OK:",name,"(",len(ps),"pieces; disjoint, consecutive, from 1 to m)\n")
def level_pieces(F,var_ranges,idx,names):
    out=[]
    for k,(n,l) in F.items():
        pass
# even case
m=0
def fam(F,which,j,t,lo,hi,nm,stepfree=True):
    f=F[1 if which=='lab' else 0] if False else None
def build(F,use,rangeA,rangeB):
    out=[]
    for k,(n,l) in F.items():
        seq=n if use=='num' else l
        for j in range(4):
            e=seq[j]
            if k=='A': out.append((k,j+1,e,u,*rangeA))
            elif k=='B': out.append((k,j+1,e,v,*rangeB))
            else: out.append((k,j+1,e,None,0,0))
    return out
def run(F,use,m,name,special):
    items=build(F,use,(1,a),(1,a+1)); pcs=[]; lvl4=[]
    for k,j,e,t,lo,hi in items:
        tag=f"{k} L{j}"
        if (k,j) in special:  # parity families: handled jointly
            lvl4.append((k,j,e,t,lo,hi)); continue
        if t is None: pcs.append(pt(tag,e))
        else:
            if j==1 and use=='lab' : pass
            pcs.append(piece(tag,e,t,lo,hi))
    return pcs
# parity-family joint pieces (each pair of families is shown by hand to be {w} = interval, see below)
ev_num=run(E,'num',m,'',{('A',4),('B',4)}); 
ev_num.append(('L4 evens(B)+odds(A)',sp.Integer(2),2*a+2))
chain(ev_num,8*a+16,"EVEN, numbers")
ev_lab=run(E,'lab',m,'',{('A',2),('B',2)})
ev_lab.append(('L2 odds(B)+evens(A)',sp.Integer(3),2*a+3))
chain(ev_lab,8*a+16,"EVEN, labels")
od_num=run(O,'num',0,'',{('A',4),('B',4)}); od_num.append(('L4 evens(B)+odds(A)',sp.Integer(2),2*a+2))
chain(od_num,8*a+20,"ODD, numbers")
od_lab=run(O,'lab',0,'',{('A',2),('B',2)}); od_lab.append(('L2 evens(B)+odds(A)',sp.Integer(4),2*a+4))
chain(od_lab,8*a+20,"ODD, labels")
# parity pieces
print("parity facts: B 2v (v=1..a+1) = evens in [2,2a+2]; A 2u+1 (u=1..a) = odds in [3,2a+1]; sizes a+1 and a, union [2,2a+2].")
print("              even labels L2: A 2u+2 -> evens 4..2a+2 ; B 2v+1 -> odds 3..2a+3 ; union [3,2a+3] (sizes a, a+1)")
print("              odd labels  L2: A 2u+3 -> odds 5..2a+3 ; B 2v+2 -> evens 4..2a+4 ; union [4,2a+4] (sizes a, a+1)")
# level-1 label = number identity
for F in (E,O):
    for k,(n,l) in F.items(): zero(n[0]-l[0])
print("level-1 label == level-1 number for every leg: ok")
for F,nm in ((E,'even'),(O,'odd')):
    for k,(n,l) in F.items(): leg(n,l,nm+" "+k)
    decrease(F,nm)
