"""The cuts named in section 4 of THEOREM.md (writer's casecheck.choose) on random words of any length: 40 to 120 letters, few or many 0s."""
import sys,random,time
sys.path.insert(0,'/home/user/graceful/src/catpos'); from casecheck import W,choose,usable
random.seed(int(sys.argv[1])); t0=time.time(); n=bad=0; from collections import Counter; C=Counter()
while time.time()-t0<float(sys.argv[2]):
    L=random.randint(30,120); eO=random.randint(0,1); p,q=random.choice([0,.02,.1,.5,.9,.98,1]),random.choice([0,.02,.1,.5,.9,.98,1]); m=random.randint(0,L)
    w=['1']*L
    for k in range(2,L):
        if k%2!=eO and random.random()<(p if k<m else q): w[k-1]='0'
    if random.random()<.5: # a few 0s near the middle or the ends only
        w=['1']*L
        for _ in range(random.randint(0,5)):
            k=random.choice([random.randint(2,8),L//2+random.randint(-8,8),L-random.randint(1,7)])
            if k%2!=eO: w[k-1]='0'
    w[0]=random.choice('01');w[-1]=random.choice('01');w=''.join(w);Q=W(w,eO)
    if '0' not in w[1:-1] and Q.eps()==(1,1): continue
    for s in set([1,2,3,L,L-1,L-2]+[L//2+i for i in range(-6,8)]+[random.randint(1,L) for _ in range(12)]):
        for lf in (False,True)[:1+(w[s-1]=='1')]:
            n+=1
            try: a,t,c,case=choose(Q,s,lf); r=usable(a,t,lf,c)
            except Exception as e: r=repr(e); case='?'
            C[case]+=1
            if r:
                bad+=1
                if bad<6: print('FAIL',w,eO,s,lf,c,case,r)
print(n,'pairs, failures',bad,dict(C))
