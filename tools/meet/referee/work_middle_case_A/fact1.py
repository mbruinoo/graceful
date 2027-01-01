"""Fact 1 of middle_case.md on real trees: reader B's opening.py builds the openings (its constants are small), this file only looks at where the
numbers are. Every placed node that is no site must have a number below S or above N-S; also the count (1): placed non-sites >= S - sites, and mobile <= H."""
import sys, os, random
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','check_opening_B'))
import opening as o
def look(name,adj,res):
    P,X,Y,num,balls,fed,offers,busy,nj=res; N=len(adj)-1; S=X+Y; M=N-S; site=set(num)
    far=[a for v,a in P.pos.items() if v not in site and S<=a<=N-S]; assert not far
    beyond=max(min(a,N-a) for v,a in P.pos.items() if v not in site)/S
    in_loc=sum(1 for v,a in P.pos.items() if v not in site and not(a<X or a>N-Y))
    removed=set().union(*[b for b,_ in balls],*fed) if balls or fed else set()
    mobile=len(adj)-len(site)-len(removed); assert mobile<=M+1 and not site&removed
    regular=sum(1 for v in range(len(adj)) for w in adj[v] if v<w and v not in removed and w not in removed and not(v in site and w in site)); assert regular<=M+1
    print(f'{name}: n={len(adj)} S={S} sites {len(site)}; non-sites outside the filled ends: {in_loc}, all within {beyond:.3f} S of an end; mobile/H={mobile/(M+1):.3f} regular/H={regular/(M+1):.3f}',flush=True)
for seed in (11,12):
    rng=random.Random(seed)
    for even in (False,True):
        t,lv=o.base(rng,150000,even); F=o.hubs(rng,t,lv,[13000,13500,13700,14001],'leaf'); big=o.hubs(rng,t,lv,[16000],'leaf'); o.hubs(rng,t,lv,[80]*40,'far'); adj=t.adj
        E=[v for v in range(len(adj)) if len(adj[v])%2==0]+big if even else big+o.many(rng,150000,6); E=sorted(set(E),key=lambda v:-len(adj[v]))
        look(f'B, start {1+even}',adj,o.route_AB(rng,adj,60,30000,E,'B',even,200,F))
    t,lv=o.base(rng,40000,False); F=o.hubs(rng,t,lv,[7000+300*i for i in range(9)],'rich'); big=o.hubs(rng,t,lv,[24000,23000,22000],'leaf'); adj=t.adj
    E=sorted(set(big+o.many(rng,40000,5)),key=lambda v:-len(adj[v])); look('A',adj,o.route_AB(rng,adj,60,20000,E,'A',False,200,F))
    t=o.Tree(); cur=0; ell=20*(2*64*o.LAM+2)*2
    for _ in range(ell*16):
        cur=t.add(cur)
        for _ in range(rng.choice((1,1,1,2))): t.add(cur)
    adj=t.adj; E=sorted(set(o.many(rng,len(adj),5)),key=lambda v:-len(adj[v])); look('C',adj,o.route_C(rng,adj,ell,8,E))
