# fresh reader: Lemmas 8-11 by recomputation: random excesses and sides; rows as in Lemma 10, D_i as in Lemma 11;
# then F, A, A' are counted up from the numbers themselves, with random lost leaves at every special node.
import random
rnd=random.Random(5);n=0;mx=0
for w in(243,6561):
    q=(w-1)//2
    for _ in range(3000):
        pos=[rnd.randint(1,4) for _ in range(rnd.randint(1,4))]; z=rnd.randint(0,3)
        nodes=[(e,rnd.randint(0,1)) for e in pos]+[(0,rnd.randint(0,1)) for _ in range(z)]+[(-1,rnd.randint(0,1)) for _ in range(1+sum(pos))]
        a=sum(e*s for e,s in nodes)%2         # sum e(side+a) = sum e side - a even
        rows={};S=1;tot=0
        small=[k for k,(e,_) in enumerate(nodes) if e<=0][:-1]; rnd.shuffle(small); used=set()
        for k in small:
            r=2+(nodes[k][1]+a)%2
            while r in used: r+=2
            used.add(r);rows[k]=r;S=max(S,r);tot+=r*(nodes[k][0]==-1)
        for k,(e,s) in enumerate(nodes):
            if e>0:
                r=S+tot+1; r+=(r-s-a)%2
                while r in used: r+=2
                used.add(r);rows[k]=r
        last=len(nodes)-1; r=sum(e*rows[k] for k,(e,_) in enumerate(nodes) if k!=last)
        assert r not in used and r>S and (r-nodes[last][1]-a)%2==0; rows[last]=r
        assert sum(nodes[k][0]*rows[k] for k in rows)==0 and len(set(rows.values()))==len(nodes)
        M=max(rows.values())+3;ex={rows[k]:nodes[k][0] for k in rows};mx=max(mx,M)
        R=[ex.get(i,0) for i in range(M)];eps=[];s=0
        for x in R: s+=x;eps.append(s)
        v=[1+x for x in eps];C=max(map(abs,eps))+max(map(abs,R))+2
        d=[C+(C-v[i])%2 for i in range(M)];d[0]=1;d[-1]=0
        sm=sum(x*y for x,y in zip(v,d)); neg=[i for i in range(M) if v[i]<0]; assert neg and 1<neg[0]<M-1 and sm%2==0
        if sm>0: k=-v[neg[0]]; st=-(-sm//(2*k)); d[neg[0]]+=2*st; sm-=2*st*k
        d[1]-=sm; assert sm<=0 and sum(x*y for x,y in zip(v,d))==0
        D=[w+x for x in d]; leaf={i:rnd.choice((0,1,7,1000)) for i in ex}
        # count up
        W=[];Dp=w-1
        for i in range(M): assert (Dp+D[i]-R[i])%2==0; W.append((Dp+D[i]-R[i])//2);Dp=D[i]
        W.append(w); A=100;A2=77;F=A+A2+q;X=q;up=0     # up: lost leaves at the front of row i (from row i-1)
        for i in range(M):
            c=leaf.get(i,0); oi=F-A-A2                 # split point, places of row i counted from A (leaves of row i-1 in front)
            base=oi-up; assert base>=q and W[i]>=w and W[i]-(base-q)>=w
            # the special node stands at place up+base = oi: its leaves get sums oi,...,oi+c-1, all others place sums +up+c
            X+=(W[i]*(W[i]-1)+W[i+1]*(W[i+1]-1))//2+R[i]*base-D[i]*base-D[i]*(D[i]-1)//2
            F+=D[i]+c; A,A2=A2,A+W[i]+up; up=c
        assert up==0 and X==0 and F-A-A2==q and W[M]==w; n+=1
print("Lemmas 8-11:",n,"random sets right; largest M",mx)
