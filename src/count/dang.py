# one or two hubs holding share a of the nodes, not v; deg v = d; random core
import sys,random; from mono import enc
R=random.Random(int(sys.argv[1])); 
for _ in range(int(sys.argv[2])):
    N=R.randint(int(sys.argv[3]),int(sys.argv[4])); d=int(sys.argv[5]); a=R.uniform(.55,.9); hubs=R.choice([1,1,2]); c=max(d+hubs+1,int(N*(1-a)))
    v=[False,[]]; al=[]
    for i in range(c):
        q=v if i<d else R.choice(al); x=[False,[]]; q[1].append(x); al.append(x)
    H=R.sample(al,hubs); w=[1,R.random()][:hubs]
    for i in range(N-c-1): R.choices(H,w)[0][1].append([False,[]])
    p=R.choice([x for x in al]); p[0]=True; print(enc(v))
