import sys, random, itertools
# placement: list lo[d] for d=1..m (edge {lo, lo+d}), tree on 0..m
def is_tree(m, lo):
    p=list(range(m+1))
    def f(x):
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    for d in range(1,m+1):
        a,b=f(lo[d]),f(lo[d]+d)
        if a==b: return False
        p[a]=b
    return True
def all_placements(m):
    for t in itertools.product(*[range(m-d+1) for d in range(1,m+1)]):
        lo=[None]+list(t)
        if is_tree(m,lo): yield lo
def rand_placement(m, tries=10**6):
    # random restart: random labelling of a random tree via rejection is hopeless; do randomized backtracking
    order=list(range(m,0,-1))
    lo=[None]*(m+1)
    p=list(range(m+1))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    cnt=[0]
    def rec(i):
        cnt[0]+=1
        if cnt[0]>tries: raise TimeoutError
        if i==m: return True
        d=order[i]; cand=list(range(m-d+1)); random.shuffle(cand)
        for a in cand:
            ra,rb=f(a),f(a+d)
            if ra==rb: continue
            p[ra]=rb; lo[d]=a
            if rec(i+1): return True
            p[ra]=ra
        return False
    return lo if rec(0) else None
def word_ok(c):
    # my own form test: automaton derived independently
    m=len(c); i=0
    while i<m and c[i]==0: i+=1
    a=i
    j=m
    while j>i and c[j-1]==2: j-=1
    b=m-j
    k=i
    while k<j:
        if c[k]==1: k+=1
        elif c[k]==2 and k+1<j and c[k+1]==0: k+=2
        else: return False,a,b
    return True,a,b
def check(m, lo, stats, full=True):
    E=[(lo[d],lo[d]+d) for d in range(1,m+1)]
    for g1 in range(m+2):
        for g2 in range(g1,m+2):
            sh=lambda z: z+(z>=g1)+(z>=g2)
            X,Y=g1,g2+1
            c=[int(lo[d]<g1<=lo[d]+d)+int(lo[d]<g2<=lo[d]+d) for d in range(1,m+1)]
            L=[sh(v)-sh(u) for u,v in E]
            assert all(L[d-1]==d+c[d-1] for d in range(1,m+1))
            dist=len(set(L))==m
            form,a,b=word_ok(c)
            stats['n']+=1
            if dist!=form: stats['crit_bad']+=1; print('CRIT',m,lo,g1,g2,c)
            if not dist:
                continue
            holes=sorted(set(range(1,m+3))-set(L))
            if holes!=[a+1,m-b+2]: stats['hole_bad']+=1; print('HOLE',m,lo,g1,g2,c,holes)
            if not full: continue
            old=[sh(z) for z in range(m+1)]; oldset=set(old)
            # brute: all hangings t1-X, t2-Y on old vertices
            good=set()
            for T1 in old:
                for T2 in old:
                    s=set(L)|{abs(T1-X),abs(T2-Y)}
                    if s==set(range(1,m+3)): good.add((T1,T2))
            # prediction: {|X-T1|,|Y-T2|} = {a+1, m-b+2}, T old
            h1,h2=a+1,m-b+2
            pred=set()
            for lx,ly in ((h1,h2),(h2,h1)):
                for T1 in (X-lx,X+lx):
                    for T2 in (Y-ly,Y+ly):
                        if T1 in oldset and T2 in oldset: pred.add((T1,T2))
            if good!=pred: stats['hang_bad']+=1
            if good: stats['D']+=1
            else: stats['form_but_noD']+=1
            # corollary: end gap
            if good and (g1==0 or g2==m+1):
                for (T1,T2) in good:
                    ok=False
                    # order A: X first (single at gap g1, leaf on t1), then Y
                    # order B: Y first (single at gap g2), then X
                    inv={sh(z):z for z in range(m+1)}
                    t1,t2=inv[T1],inv[T2]
                    for first in ('X','Y'):
                        g=g1 if first=='X' else g2; t=t1 if first=='X' else t2
                        s1=lambda z: z+(z>=g)
                        Ls=[s1(v)-s1(u) for u,v in E]+[abs(s1(t)-g)]
                        if sorted(Ls)==list(range(1,m+2)): ok=True
                    stats['endD']+=1
                    if not ok: stats['cor_bad']+=1; print('COR',m,lo,g1,g2,t1,t2)
                    if g1==0 and g2==m+1: stats['both_ends']+=1
def new():
    return dict(n=0,crit_bad=0,hole_bad=0,hang_bad=0,D=0,form_but_noD=0,endD=0,cor_bad=0,both_ends=0)
if __name__=='__main__':
    M=int(sys.argv[1])
    for m in range(1,M+1):
        st=new(); P=0
        for lo in all_placements(m): P+=1; check(m,lo,st)
        print('m',m,'placements',P,st,flush=True)
    random.seed(1)
    for m in (12,20,30,50,80):
        st=new(); k=0
        while k<(40 if m<=30 else 15):
            try: lo=rand_placement(m)
            except TimeoutError: continue
            if lo: check(m,lo,st, full=(m<=50)); k+=1
        print('random m',m,'samples',k,st,flush=True)
    # pure-word check: criterion on arbitrary interval families (not trees), larger m
    bad=0
    for _ in range(20000):
        m=random.randint(1,60)
        lo=[None]+[random.randint(0,m-d) for d in range(1,m+1)]
        g1=random.randint(0,m+1); g2=random.randint(g1,m+1)
        c=[int(lo[d]<g1<=lo[d]+d)+int(lo[d]<g2<=lo[d]+d) for d in range(1,m+1)]
        L=[d+c[d-1] for d in range(1,m+1)]
        f,a,b=word_ok(c)
        if (len(set(L))==m)!=f: bad+=1
        elif f and sorted(set(range(1,m+3))-set(L))!=[a+1,m-b+2]: bad+=1
    # and exhaustive over all words over {0,1,2} up to length 12
    for m in range(1,13):
        for c in itertools.product((0,1,2),repeat=m):
            L=[d+c[d-1] for d in range(1,m+1)]; f,a,b=word_ok(list(c))
            if (len(set(L))==m)!=f: bad+=1
            elif f and sorted(set(range(1,m+3))-set(L))!=[a+1,m-b+2]: bad+=1
    print('word-level bad',bad)
