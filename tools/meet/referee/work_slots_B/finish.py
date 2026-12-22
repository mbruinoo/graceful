"""Settle the slots a sampled run left open.  usage: finish.py FILE (lines: branch f found balance, hex)"""
import sys
from multiprocessing import Pool
from solve import parse,solve
def job(l):
    s,f,S,b=l.split();f=int(f);o=int(b,16)&~int(S,16);r=[]
    P=parse(s)
    for t in range((f+1)//2):
        if (o>>t&1) and (o>>(f-1-t)&1): r.append((t,solve(P,t,100,1)[0]))     # found at the mirror slot counts as found
    return s,f,r
L=open(sys.argv[1]).read().split("\n")[:-1]; tail=0;rest=[];asked=yes=0
with Pool(4) as p:
    for s,f,r in p.imap_unordered(job,L,4):
        asked+=len(r);yes+=sum(x=="yes" for _,x in r); bad=[(t,x) for t,x in r if x!="yes"]
        if not bad: continue
        one=len(parse(s))>1 and parse(s).count(0)==1
        if one and bad==[(0,"no")]: tail+=1
        else: rest.append((s,f,bad))
print("open branches",len(L),"slots asked",asked,"found",yes,"tails missing exactly both ends",tail,"rest",len(rest))
for x in rest: print(*x)
