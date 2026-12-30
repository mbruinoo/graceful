import csv,sys,math,random,itertools
from collections import defaultdict,Counter
S=sys.argv[1]
print('FEATURES: share of all receipts | worst tree share (trees with none)')
names=None
for n in range(8,14):
    R=list(csv.DictReader(open(f'{S}/n{n}.trees.csv'))); R=[r for r in R if int(r['slices'])]
    names=[c for c in R[0] if c not in('tree','labellings','slices') and not c.startswith('some')]
    tot=sum(int(r['slices']) for r in R)
    print(n,' '.join(f"{sum(int(r[c]) for r in R)/tot:.3f}|{min(int(r['some_end_'+c])/int(r['labellings']) for r in R):.4f}({sum(int(r['some_end_'+c])==0 for r in R)})" for c in names))
print(names)
def chance(n,k):
    # a random legal receipt: centre, joint, leaves at random with all lengths different
    c=Counter(); tot=0
    for ce in range(n):
        for a in range(n):
            if a==ce: continue
            for L in itertools.combinations([x for x in range(n) if x not in(ce,a)],k):
                D={abs(ce-x) for x in L}|{abs(ce-a)}
                if len(D)==k+1: tot+=1; c.update(D)
    return c,tot
for n in (12,13):
    H=list(csv.DictReader(open(f'{S}/n{n}.hist.csv')))
    for k in (1,2,3):
        h={int(r['value']):int(r['count']) for r in H if r['what']=='length' and int(r['leaves'])==k}; t=sum(h.values())/(k+1)
        c,tot=chance(n,k)
        print('n',n,'leaves',k,'chance each length is paid: actual',[round(h.get(i,0)/t,2) for i in range(1,n)],'random star',[round(c[i]/tot,2) for i in range(1,n)])
        for w in('centre_from_end','joint_from_end'):
            q={int(r['value']):int(r['count']) for r in H if r['what']==w and int(r['leaves'])==k}; z=sum(q.values()); print('   ',w,[round(q.get(i,0)/z,3) for i in range((n+1)//2)])
for n in range(8,13):
    seen=defaultdict(set); per=defaultdict(set)
    for r in csv.DictReader(open(f'{S}/n{n}.receipts.csv')):
        k=int(r['leaves']); t=(int(r['centre']),int(r['joint']),tuple(map(int,r['star_leaf_numbers'].split()))); seen[k].add(t); per[k,r['rest_from_joint']].add(t)
    for k in (1,2,3):
        legal=set()
        for ce in range(n):
            for a in range(n):
                if a==ce: continue
                for L in itertools.combinations([x for x in range(n) if x not in(ce,a)],k):
                    if len({abs(ce-x) for x in L}|{abs(ce-a)})==k+1:
                        f=lambda x:n-1-x
                        legal.add(min((sum(1<<x for x in L)|1<<ce,ce,a,L),(sum(1<<f(x) for x in L)|1<<f(ce),f(ce),f(a),tuple(sorted(map(f,L)))))[1:])
        def top(t,m):
            # can the m longest lengths still be placed? brute force over positions, respecting the star's numbers and its own arcs
            ce,a,L=t; S0={ce,*L}; arcs={frozenset((ce,x)) for x in (*L,a)}; own={abs(ce-x) for x in (*L,a)}
            for l in range(n-1,n-1-m,-1):
                if l in own: continue
                if not any(i not in S0 and i+l not in S0 for i in range(n-l)): return False
            return True
        never=legal-seen[k]
        sh=sorted(len(v)/len(legal) for (kk,_),v in per.items() if kk==k)
        print(n,k,'legal',len(legal),'ever seen',len(seen[k]),'never',len(never),'never but no single length blocked',sum(top(t,n-1) for t in never),'seen though blocked',sum(not top(t,n-1) for t in seen[k]),'| share of legal receipts one rest can use: median %.2f max %.2f'%(sh[len(sh)//2],sh[-1]))
