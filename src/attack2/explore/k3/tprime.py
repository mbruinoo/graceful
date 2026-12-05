# Sub-puzzle left by the natural opening: tree T' = h1(M leaves) - P - c - y - h2(M leaves), labels 0..t, t=2M+4,
# c=0, P=t fixed. Growth order. Print the search tree (all partial placements) to see where it dies.
import sys
M=int(sys.argv[1]); t=2*M+4; maxd=int(sys.argv[2]) if len(sys.argv)>2 else 99
adj={'c':['y','P'],'P':['c','h1'],'y':['c','h2'],'h1':['P']+[f'a{i}' for i in range(M)],'h2':['y']+[f'b{i}' for i in range(M)]}
lab={'c':0,'P':t}; owner={0:'c',t:'P'}
sols=[]; dead={}
def kind(v): return v if v[0] not in 'ab' else ('a*' if v[0]=='a' else 'b*')
def rec(L,trace):
    if L==0: sols.append(dict(lab)); return
    moved=False
    for a,v in list(owner.items()):
        for b in (a+L,a-L):
            if b<0 or b>t or b in owner: continue
            nb=[w for w in adj.get(v,[]) if w not in lab]
            # leaves interchangeable
            seen=set(); 
            for w in nb:
                k=kind(w)
                if k in seen: continue
                seen.add(k)
                lab[w]=b; owner[b]=w; moved=True
                rec(L-1,trace+[(L,v,a,kind(w),b)])
                del lab[w]; del owner[b]
    if not moved:
        dead.setdefault(L,[]).append(trace)
rec(t-1,[])
print('M',M,'t',t,'solutions',len(sols))
for s in sols: print('  ',sorted(s.items(),key=lambda x:x[1]))
for L in sorted(dead): print(' dead at length',L,':',len(dead[L]))
if maxd<99:
    for L in sorted(dead):
        for tr in dead[L][:maxd]: print(L,' '.join(f'{x[0]}:{x[1]}{x[2]}->{x[3]}{x[4]}' for x in tr))
