"""INNER4, section 5: are the hypotheses of sizes.py true for real words? Random words, v, t; the real numbers of nodes are put into every inequality "holds" of the short and the long problem (between any two cuts). test_sizes.py WORDS SEED"""
import random,sys
import numpy as np
import sizes as Z
def word(g,L):
    w=''; 
    while len(w)<L:
        k=g.choice([3,10,50,300]); m=g.choice(['1','01','001','0011','011','mix','mix1'])
        w+=''.join(g.choice('01') for _ in range(k)) if m=='mix' else ''.join(g.choice('1110') for _ in range(k)) if m=='mix1' else m*(k//len(m)+1)
    while '000' in w: w=w.replace('000','001')
    return w[:L]
def main(M,seed):
    g=random.Random(seed); bad=tested=words=0; worst=9e9
    while words<M:
        w=word(g,int(10**g.uniform(2.6,3.7))); L=len(w); v=g.randrange(1,L-1); 
        if g.random()<.6: v=max(1,v//10)
        lf=w[v]=='1' and g.random()<.5; V=(v&1)^lf
        c=np.zeros((L+1,2),int)
        for i,ch in enumerate(w): c[i+1]=c[i]; c[i+1][(i&1)^V]+=1; c[i+1][1-((i&1)^V)]+=ch=='1'            # column 0: side of v
        X=c[v]; Y=c[L]-c[v+1]; R=c[L][0]
        if X[0]>Y[0]: continue
        t=(R-1)//2 if g.random()<.5 else g.randrange(60,(R-1)//2+1) if R>125 else 0
        if t<60: continue
        words+=1; Z.T0=float(t); Z.e=1/t; Z.NU=(c[L].sum()-1e-9)/t; right=c[v+1:]-c[v+1]; left=X-c[:v+1][::-1]                      # nodes from v outwards
        def real(cuts,k):                                                  # nodes on O up to the first cut with k nodes on R, or None
            z=np.flatnonzero(cuts[:,0]==k); return None if len(z)==0 else int(cuts[z[0]][1])      # always the first such cut, counted from v
        x={'XR':X[0],'XO':X[1],'Rt':R,'YO':Y[1]}
        if X[0]<=.95*t:
            Z.setN(g.choice([20,40,80])); k=min(int(X[0]*Z.N/t),int(.95*Z.N)-1); P=Z.short_problem(k); chains=P.chains
            for ch,(cuts,last,tie) in enumerate(chains):
                have=[]
                for i,(n,_,_) in enumerate(cuts):
                    if n[0]=='H': r=(t-X[0] if n[2] else 0)+(n[1]*t)//Z.N; o=real(right,r)
                    else: r=(n[1]*t)//Z.N; o=real(left,r)
                    if o is None:
                        if tie(i): print('BAD tie',n,t,w[:80]); bad+=1
                        continue
                    x[n]=o; have.append(i)
                for i,j in [(-1,j) for j in have]+[tuple(sorted(g.sample(have,2))) for _ in range(60) if len(have)>1]+[(i,None) for i in have if tie(i)]:
                    for a,co in P.rowof(ch,i,j):
                        s=sum(q*x[k_] for k_,q in a.items())/t+co; tested+=1; worst=min(worst,s*t)
                        if s<-1e-9: bad+=1; print('BAD',ch,cuts[i][0] if i>=0 else 'start',cuts[j][0] if j is not None else 'end',s*t)
            rows=[(P.A.getrow(i),P.B[i]) for i in range(P.A.shape[0])]
        else:
            q=lambda a: next((lo,hi) for lo,hi in ((.95,1.),(1.,1.9),(1.9,99)) if lo*t<=a<=hi*t); a,b=q(X[0]),q(Y[0]); got=[]; keep=Z.Problem.run
            Z.Problem.run=lambda S,tl=0: got.append(S); Z.run_long(*a,*b,1); Z.Problem.run=keep; P=got[0]
            for s,cuts,S in (('G',left,X),('H',right,Y)):
                for j,kp in enumerate(Z.KAPS):
                    f=int(kp*t+1e-9); 
                    for nm,r in (('s',t-f),('k',S[0]-f)):
                        o=real(cuts,r) if r>=0 else None; x[(s,nm,j)]=o
                o=real(cuts,t); x[s+'1']=o
            rows=[(P.A.getrow(i),P.B[i]) for i in range(P.A.shape[0])]
        for a,co in rows:
            n=[P.V[i] for i in a.indices]
            if any(x.get(k_) is None for k_ in n if k_!='rho'): continue
            s=co-sum(q*x[k_] for k_,q in zip(n,a.data) if k_!='rho')/t; tested+=1; worst=min(worst,s*t)
            if s<-1e-9: bad+=1; print('BAD base',[(k_,x[k_]) for k_ in n],s*t,'t',t)
    print('words',words,'inequalities',tested,'false',bad,'least value (nodes) %.2g'%worst); return bad
if __name__=='__main__': sys.exit(main(int(sys.argv[1]),int(sys.argv[2]))>0)
