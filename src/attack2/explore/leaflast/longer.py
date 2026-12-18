# Candidate: every placement reached leg by leg accepts any leg strictly longer than all its legs.
# Random strictly increasing leg lists, total about N edges; greedy insert with random seeds; any 'no' kills it.
#   python3 longer.py N TRIALS
import sys,random,importlib
N,T=int(sys.argv[1]),int(sys.argv[2]); sys.argv=['x','60','1']
import spiderseq as S
S.TL=60
random.seed(7); tot=no=unk=0
for t in range(T):
    legs=[]; L=random.randint(1,3)
    while sum(legs)+L<=N: legs.append(L); L+=random.randint(1,3)
    f=[[(legs[0]-i//2) if i%2==0 else (i+1)//2 for i in range(legs[0])]]
    for L in legs[1:]:
        r,g=S.insert(f,L,random.randint(1,10**6)); tot+=1
        if r=='no': no+=1; print('REFUSED',legs,'at leg',L,'placement',f,flush=True); break
        if r=='?': unk+=1; print('timeout',legs,'at',L,flush=True); break
        f=g
    print(t,legs,'inserts so far',tot,'refused',no,'timeouts',unk,flush=True)
