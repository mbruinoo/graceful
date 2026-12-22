# exact check of the swap rules on random leaf-rich lines.  python3 swapcheck.py seed count
import sys, random
from build import build, randtree, brackets, graceful
def sorted_gaps(E):
    N=len(E); r={}
    for g in range(1,N+1):
        over=[b-a for a,b in E if a<g<=b]; k=len(over)
        if not over or min(over)>N-k: r[g]=N-k          # h = number of brackets not over the gap
    return r
def main(seed,cnt):
    rng=random.Random(seed); C={}
    for _ in range(cnt):
        ch=randtree(rng,rng.randint(2,14)); pos=build(ch,rng); par={c:p for p in ch for c in ch[p]}
        N=max(pos.values())+rng.randint(0,5); E=brackets(ch,pos,N); assert graceful(E,N)
        used=set(pos.values()); G=sorted_gaps(E)
        for q in rng.sample(sorted(pos),min(4,len(pos))):
            x=pos[q]
            if x==0: continue
            P=[]
            for a in rng.sample(range(1,x),min(x-1,12)):
                if 2*a<x: P+= [('leg3',(a,x-a,x-2*a),[(x,a),(a,x-a),(x-a,x-2*a)]),('pair',(a,x-a),[(x,a),(x,x-a)])]
            if x%2==0: P.append(('one leaf',(x//2,),[(x,x//2)]))
            if x%4==0: P.append(('leg2',(x//2,x//4),[(x,x//2),(x//2,x//4)]))
            if x%3==0: P.append(('leg2',(x//3,2*x//3),[(x,x//3),(x//3,2*x//3)]))
            for nm,S,B in P:
                if len(set(S))<len(S) or set(S)&used: continue
                k=len(S); F=[e for e in E if not(e[0]==0 and e[1] in S)]+[(min(e),max(e)) for e in B]+[(0,N+i) for i in range(1,k+1)]
                t=C.setdefault(nm,[0,0,0,0,0]); t[0]+=1; t[1]+=not graceful(F,N+k)
                H=sorted_gaps(F)
                for g,h in rng.sample(sorted(G.items()),min(6,len(G))):
                    keep = H.get(g)==h
                    say = x<g or (nm=='leg3' and S[0]<g<=S[2]) or (nm=='pair' and S[0]<g<=S[1])
                    # the gap must separate leaves of v in both groups for "only if"; count both directions
                    t[2]+=1; t[3]+= say and not keep; t[4]+= keep and not say
    for nm in C: print(nm,'swaps %d not graceful %d | gap tests %d  rule says kept but lost %d  kept against the rule %d'%(nm and (C[nm][0]) or 0,*C[nm][1:]))
if __name__=='__main__': main(int(sys.argv[1]),int(sys.argv[2]))
