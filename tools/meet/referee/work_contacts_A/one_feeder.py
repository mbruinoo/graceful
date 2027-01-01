"""Referee A, contacts 5.5: route B of the opening with ONE feeder at local 0, both starts, arithmetic only (own code).
Checks: every place 0..S-1 paid once, no number twice, both ends filled, no jump, no filler, inner left numbers thin."""
def run(start,L,S,sites):
    X,p=(1,1) if start==1 else (2,2); Y=S-X; left={}; right={}; paid=[0]*(S+10)
    def l(a,t): assert a not in left,a; left[a]=t
    def r(b,t): assert b not in right,b; right[b]=t
    if start==1: r(1,'q2');l(0,'q3');r(0,'q4');l(2,'q5');l(1,'h')
    else: l(3,'q1');r(0,'q2');l(0,'q3');r(1,'q4');l(1,'q5');l(2,'h')
    for h in range(3 if start==1 else 4): paid[h]+=1
    for a in sites: l(X+a,'site')
    v={0:1}; spare={0:1}; fresh={}; fed=0
    for y in range(2,Y):
        i=y//L
        if y%L==0 and i>=1 and y+L//4+p<S:
            j=3*i//4
            for cand in range(y,y+L//4):
                x=cand+p-v[j]
                if x not in left: break
            else: raise SystemExit('no room')
            v[i]=cand; fresh[cand]=(j,x); spare[i]=2
        if y in fresh:
            j,x=fresh[y]; r(y,'centre'); assert spare[j]>0; spare[j]-=1; l(x,'spare'); assert v[j]+x==y+p
        else: r(y,'fed'); fed+=1
        paid[y+p]+=1
    assert all(k==1 for k in paid[:S]) and not any(paid[S:]) and all(a in left for a in range(X)) and len(right)==Y and max(right)==Y-1
    xs=sorted(a for a,t in left.items() if t=='spare'); dens=max((k+1)/(x+1)*L for k,x in enumerate(xs) if x>20*L)
    off=sum(1 for i in v if i%3 and v[i]<S/5 and spare[i]>0)
    print('start',start,'L',L,'S',S,': all places paid once; neighbours of h used',fed,'; spares below r at most %.2f r/L (r>20L); offers %.2f S/(10L); largest spare %.2f S'%(dens,off*10*L/S,max(xs)/S))
for s in (1,2):
    run(s,64,200000,[30*64*k for k in range(1,12)]); run(s,256,1000000,[30*256*k for k in range(1,9)])
