import subprocess,os,sys
sys.dont_write_bytecode=True
tot=0; kinds={}
for N in range(7,21):
    for a in range(2,N):
      for b in range(a,N):
        c=N-a-b
        if c<b: continue
        out=subprocess.run(['./exall','1','0',str(a),str(b),str(c)],capture_output=True,text=True,env=dict(os.environ,ALL='1',SHOW='1')).stdout
        for line in out.splitlines():
            if '|' not in line: continue
            legs=[list(map(int,s.split())) for s in line.split('|') if s.strip()]
            labs=sorted(x for l in legs for x in l)
            rank={v:i+1 for i,v in enumerate(labs)}
            w={v:0 for v in labs}
            for l in legs:
                p=0
                for j,x in enumerate(l):
                    if j>=1:
                        lo=min(p,x); w[lo]+=2
                    p=x
                w[l[-1]]+=1
            word=[w[v] for v in labs]
            E=sum(1 for l in legs if len(l)%2==0); O=3-E
            H=(N-3-E)//2
            lad=[4]*H+[3]*E+[1]*O+[0]*(N-H-E-O)
            diff=[i for i in range(N) if word[i]!=lad[i]]
            if not diff: kind='ladder'
            elif diff==[H-1,H] and word[H-1]==3 and word[H]==4: kind='alpha'
            elif diff==[H+E+O-1,H+E+O] : kind='beta'
            else: kind='OTHER'; print('OTHER',line,word,lad)
            ok=all(l[0]>l[1] for l in legs) and all(all((l[i]>l[i-1])==(i%2==0) for i in range(1,len(l))) for l in legs)
            if not ok: print('nonzigzag',line)
            firsts=sorted(l[0] for l in legs)[::-1]
            if not (firsts[0]==N+1 and firsts[1]==N and firsts[2] in (N-1,N-2)): print('X fail',line)
            kinds[kind]=kinds.get(kind,0)+1; tot+=1
print(tot,kinds)
