import sys; sys.dont_write_bytecode=True
from refL import *
import itertools, random
random.seed(11)
def mapseam(S,p,tau,k):
    out=set()
    for q,t in S:
        out.add((q,t) if q<=p else (q+k,t+k))
    out.add((p+k,tau+k)); return out
tested=0; found=0
for J,M in ((3,1),(3,3),(4,1),(4,2),(5,1),(5,2),(6,2),(7,2),(8,1)):
    st=base(J,M); p={3:5,6:10}.get(J,2*J); tau=p-J
    S=set(seams(st))
    hubs=[s[1] for s in st]
    for trial in range(60):
        k=random.randint(1,6)
        bs=[random.choice(hubs) for _ in range(k)]
        sols=[]
        for sg in itertools.permutations(range(1,k+1)):
            pi=[sg[i]+bs[i]-J for i in range(k)]
            if sorted(pi)==list(range(1,k+1)): sols.append((list(sg),pi))
        tested+=1
        if not sols: continue
        found+=1
        for sg,pi in random.sample(sols,min(3,len(sols))):
            new=insert_block(st,p,bs,sg,pi)
            assert is_growth(new),(J,M,bs,sg)
            assert set(seams(new))>=mapseam(S,p,tau,k),(J,M,bs)
print("U1 random multisets tested",tested,"with solutions",found)
# negative controls: wrong sigma/pi (pi-sigma != b-c) should fail; hub with mid<=p
st=base(4,2); bs=[st[0][1]]; 
