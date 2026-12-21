# Referee check of src/families1/WRITEUP.md R3, R4, F1: build chains from the written recipe, check every line.
import sys
def graceful(line, E):
    pos={v:i for i,v in enumerate(line)}; m=len(line)
    ls=sorted(abs(pos[u]-pos[v]) for u,v in E if u in pos and v in pos)
    return len(ls)==m-1 and ls==list(range(1,m))
def edges_of(names, E): return [(u,v) for u,v in E if u in names and v in names]
def check_chain(lines, E):
    # each line graceful for the induced tree; consecutive lines: old order kept, 1 or 2 new leaves on old vertices
    for i,ln in enumerate(lines):
        S=set(ln); Ei=edges_of(S,E)
        if len(Ei)!=len(ln)-1 or not graceful(ln,Ei): return f"line {i} not graceful: {ln}"
        if i==0:
            if len(ln)!=2: return "does not start from one edge"
            continue
        prev=lines[i-1]; P=set(prev)
        if [v for v in ln if v in P]!=prev or not P<=S: return f"order/containment broken at {i}"
        new=[v for v in ln if v not in P]
        if len(new) not in (1,2): return f"step {i} adds {len(new)}"
        for v in new:
            nb=[u for (a,b) in Ei for u in (a,b) if v in (a,b) and u!=v]
            if len(nb)!=1 or nb[0] not in P: return f"step {i}: {v} not a leaf on an old vertex"
    return None
def core_slots(M):
    T=M+2; q=['w']+[f'p{i}' for i in range(1,M+1)]
    line=[None]*(T+1); line[0]='B'; line[1]='A'
    for i in range(M+1):
        s = T if i==0 else (2+(i-1)//2 if i%2 else T-i//2)
        assert line[s] is None; line[s]=q[i]
    return line
def core_chain(M):
    # reverse peel: B, A, then w, p1, ..., each must be on an end slot
    line=core_slots(M); seq=[line]; order=['B','A','w']+[f'p{i}' for i in range(1,M)]
    for v in order:
        assert v in (line[0],line[-1]), (M,v,line)
        line=[u for u in line if u!=v]; seq.append(line)
    assert len(line)==1
    return seq[::-1][1:]   # from the 2-dot line
def tree_edges(a,b,L):
    E=[('A','w'),('B','w')]+[('A',f'x{i}') for i in range(1,a+1)]+[('B',f'y{i}') for i in range(1,b+1)]
    path=['w']+[f'p{i}' for i in range(1,L+1)]
    E+=[(path[i],path[i+1]) for i in range(L)]
    return E
def ins(line,core_gap,block,core): # place block just before core slot core_gap (core given as list)
    pass
def two_block(core, g1, blk1, g2, blk2):
    return core[:g1]+blk1+core[g1:g2]+blk2+core[g2:]
def family(a,b,L):
    """return (name, chain) or None if no family claims (a,b,L); requires a<=b handled by swap outside"""
    out=[]
    # R3 / R4 / F1 as written
    if L==1 and a<=b:
        chain=core_chain(1)  # B A p1 w? check
        for t in range(1,a+1):
            chain.append(['B']+[f'x{i}' for i in range(1,t+1)]+['A','p1']+[f'y{i}' for i in range(1,t+1)]+['w'])
        out.append(('R3 L=1',chain))
    if L>=7 and L%15==7 and a<=b:
        core=core_slots(L); T=L+2; s=(L+8)//5; j=2*s-4; c=T-j
        chain=core_chain(L)
        for t in range(1,a+1):
            chain.append(two_block(core,s,[f'y{i}' for i in range(1,t+1)],c,[f'x{i}' for i in range(1,t+1)]))
        out.append(('R3 L=7 mod 15',chain))
    if L%15==13 and a<=b:
        core=core_slots(L); T=L+2; s=(L+7)//5; j=2*s-3; c=T-j
        chain=core_chain(L)
        for t in range(1,a+1):
            chain.append(two_block(core,s,[f'x{i}' for i in range(1,t+1)],c,[f'y{i}' for i in range(1,t+1)]))
        out.append(('R3 L=13 mod 15',chain))
    if L>=16 and L%15==1 and a%2==0:
        core=core_slots(L); T=L+2; s=(L+9)//5; j=2*s-4; c=T-j
        chain=core_chain(L)
        for t in range(1,a//2+1):
            chain.append(two_block(core,s,[f'xl{i}' for i in range(1,t+1)],c,[f'xr{i}' for i in range(1,t+1)]))
        out.append(('R4',chain))
    if L>=4 and L%3==1:
        h=(L-1)//3; d=(h+1)//2
        if a>=d and (a-d)%2==0:
            core=core_slots(L-1); s=h+2; chain=core_chain(L-1)
            for t in range(1,d+1): chain.append(core[:s]+[f'x{i}' for i in range(1,t+1)]+core[s:])
            u=0; chain.append(core[:s]+[f'p{L}']+[f'x{i}' for i in range(1,d+1)]+core[s:])
            for u in range(1,(a-d)//2+1):
                left=[f'xl{i}' for i in range(u,0,-1)]; right=[f'x{i}' for i in range(1,d+1)]+[f'xr{i}' for i in range(1,u+1)]
                chain.append(core[:s]+left+[f'p{L}']+right+core[s:])
            out.append(('F1',chain))
    res=[]
    for name,chain in out:
        # remaining y's as end inserts on the top slot
        line=chain[-1]
        have=sum(1 for v in line if v.startswith('y'))
        for i in range(have+1,b+1): line=line+[f'y{i}']; chain.append(line)
        res.append((name,chain))
    return res
def rename(a,b,L,chain):
    # F1 uses xl/xr names: map to x1..xa
    final=chain[-1]; xs=[v for v in final if v.startswith('x')]
    mp={v:f'x{i+1}' for i,v in enumerate(sorted(xs,key=lambda v:(v[:2],int(v.lstrip('xlr')))))}
    return [[mp.get(v,v) for v in ln] for ln in chain]
if __name__=='__main__':
    AMAX,LMAX,BMAX=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    from collections import Counter
    stat=Counter(); bad=0
    for L in range(1,LMAX+1):
        if L%3!=1: continue
        for a in range(0,AMAX+1):
            for b in range(0,BMAX+1):
                for name,chain in family(a,b,L):
                    chain=rename(a,b,L,chain)
                    E=tree_edges(a,b,L)
                    err=check_chain(chain,E)
                    fin=set(chain[-1]); allv={u for e in E for u in e}
                    if err is None and fin!=allv: err="final tree wrong"
                    if err: bad+=1; print("FAIL",name,a,b,L,err) if bad<10 else None
                    stat[name]+=1
    print(dict(stat),"failures",bad)
