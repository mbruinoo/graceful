"""Referee B: replays the pictures of closed rounds printed by the worker's round.py / pairround.py. Capital = spine node, small = its leaf. Left row outermost first, right row from the throat.
Finds the end depths itself: tries every assignment of depths consistent with closing, then stacks 6 copies."""
import itertools
P=[(3,1,'A2 a1 b1 B2 | B1 A1 b2 a2',2),
(5,1,'c3 C2 a1 e4 A2 d2 b1 a3 c1 A4 D1 B4 e2 C4 b3 d4 E1 B2 D3 E3 | E2 e3 E4 D2 d3 D4 B3 b4 B1 A1 e1 d1 C1 c4 b2 a4 C3 A3 a2 c2',4),
(6,1,'b3 E1 E3 b1 e2 a3 d2 c1 a1 B2 D3 D1 f2 F3 F1 A2 c3 C2 | C3 F2 C1 c2 D2 A1 A3 a2 B1 f3 E2 B3 b2 e1 f1 d1 e3 d3',3),
(5,2,'e2 b1 b1 E1 c1 e2 a1 B2 a1 c1 d2 A2 C2 d2 D1 | D2 C1 d1 c2 a2 B1 a2 A1 d1 b2 e1 e1 c2 b2 E2',2),
(5,2,'c1 a1 b1 a1 d1 d1 A2 c1 e2 b1 C2 e2 D2 B2 E1 | E2 e1 e1 b2 B1 d2 c2 b2 c2 D1 C1 d2 A1 a2 a2',2)]
for _,q,s,r in P:
    l,rr=[z.split() for z in s.split('|')];pos=[(x,0,len(l)-i) for i,x in enumerate(l)]+[(x,1,i+1) for i,x in enumerate(rr)];m=len(pos);cnt=(len(l),len(rr))
    S={};L=[]
    for x,sd,d in pos:
        if x[0].isupper(): S[x]=(sd,d)
    ok=True
    for x,sd,d in pos:
        if x[0].islower(): t=S[x.upper()];ok&=t[0]!=sd;L.append(t[1]+d-1)
    arms=sorted({x[0] for x in S});k=len(arms)
    for a in arms:
        for j in range(2,r+1): u,v=S[a+str(j-1)],S[a+str(j)];ok&=u[0]!=v[0];L.append(u[1]+v[1]-1)
    left=set(range(1,m+1))-set(L);ok&=len(left)==k and len(L)==m-k
    out=[(S[a+str(r)][0],S[a+str(r)][1]-1) for a in arms];sol=None
    for mir in (0,1):
        for p in itertools.permutations(left):
            D=[(1-S[a+'1'][0],p[i]-cnt[1-S[a+'1'][0]]-S[a+'1'][1]) for i,a in enumerate(arms)]
            if sorted((s^mir,d) for s,d in D)==sorted(out): sol=(mir,D);break
        if sol: break
    if sol:
        mir,D=sol;ends=D;tot=[];fl=0
        for c in range(6):
            tot=[x+m for x in tot]+L;new=[]
            for s_,d in ends:
                i=D.index((s_^fl,d));a=arms[i];tot.append(d+cnt[s_^fl]+S[a+'1'][1]);new.append((out[i][0]^fl,out[i][1]))
            ends=new;fl^=mir
        ok&=sorted(tot)==list(range(1,6*m+1))
    print(f'k={k} r={r} leaves={q} ring={m}: own brackets fit {ok}, closes {"mirror" if sol and sol[0] else bool(sol)}, ends {["LR"[s]+str(d) for s,d in sol[1]] if sol else None}')
