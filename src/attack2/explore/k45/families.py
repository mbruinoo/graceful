# families.py K M1 M2 M3 ... -- find solution "shapes" present at every listed M whose numbers are linear in M.
# Shape of a solution: per stem (in mid-descending order) the sorted leaf list cut into runs of equal gaps;
# a gap that appears once is a 'jump' (its size is a parameter), a run of >=2 equal gaps keeps its gap in the shape.
import sys,ast
def shape(sol):
    S=[];P=[]
    for mid,hub,ls in sol:
        ls=list(ls); d=[ls[i+1]-ls[i] for i in range(len(ls)-1)]
        runs=[]; i=0
        while i<len(d):
            j=i
            while j<len(d) and d[j]==d[i]: j+=1
            runs.append((d[i],j-i)); i=j
        st=[];pr=[mid,hub,ls[0]]
        for g,c in runs:
            if c==1: st.append('J'); pr.append(g)
            else: st.append(g); pr.append(c)
        S.append(tuple(st)); P+=pr
    return tuple(S),P
def load(K,M):
    out=[]
    for line in open('out/k%dm%d.txt'%(K,M)):
        if line.startswith('#'): continue
        out.append(ast.literal_eval(line))
    return out
K=int(sys.argv[1]); Ms=[int(x) for x in sys.argv[2:]]
D=[]
for M in Ms:
    d={}
    for s in load(K,M):
        S,P=shape(s); d.setdefault(S,[]).append((P,s))
    D.append(d)
common=set(D[0]).intersection(*D[1:])
found=0
for S in common:
    # try all combinations along the M's: require linear params (equal steps when Ms equally spaced)
    def go(i,chosen):
        global found
        if i==len(Ms):
            Ps=[c[0] for c in chosen]
            ok=all((Ps[k+1][t]-Ps[k][t])*(Ms[1]-Ms[0])==(Ps[1][t]-Ps[0][t])*(Ms[k+1]-Ms[k]) for k in range(len(Ms)-1) for t in range(len(Ps[0])))
            if ok:
                found+=1
                if found<=40:
                    print('FAMILY',S)
                    for M,c in zip(Ms,chosen): print('  M=%d'%M,c[1])
            return
        for c in D[i][S]:
            if i>=2:
                Ps=[x[0] for x in chosen]+[c[0]]
                if not all((Ps[i][t]-Ps[i-1][t])*(Ms[1]-Ms[0])==(Ps[1][t]-Ps[0][t])*(Ms[i]-Ms[i-1]) for t in range(len(Ps[0]))): continue
            if i==1 and False: pass
            go(i+1,chosen+[c])
    go(0,[])
print('families',found)
