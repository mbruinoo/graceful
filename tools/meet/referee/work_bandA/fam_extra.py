from fam_ref import *
# mutation: F1 with d+1 right x's must fail; R3 with s+1 must fail
L=10; h=3; d=2; core=core_slots(L-1); s=h+2; E=tree_edges(d+1,0,L)
ch=core_chain(L-1)+[core[:s]+[f'x{i}' for i in range(1,t+1)]+core[s:] for t in range(1,d+2)]+[core[:s]+[f'p{L}']+[f'x{i}' for i in range(1,d+2)]+core[s:]]
print("mutant F1 caught:", check_chain(ch,E) is not None)
L=7; core=core_slots(L); T=L+2; s=(L+8)//5+1; c=T-(2*s-4); E=tree_edges(2,2,L)
ch=core_chain(L)+[two_block(core,s,[f'y{i}' for i in range(1,t+1)],c,[f'x{i}' for i in range(1,t+1)]) for t in (1,2)]
print("mutant R3 caught:", check_chain(ch,E) is not None)
# big cases
for (a,b,L) in [(40,45,127),(61,3,301),(2,50,196),(45,47,193),(57,0,400),(100,101,22)]:
    for name,chain in family(min(a,b),max(a,b),L):
        chain=rename(a,b,L,chain); E=tree_edges(min(a,b),max(a,b),L)
        print(a,b,L,name,len(chain[-1]),"dots:", check_chain(chain,E) or "ok")
# coverage recount
def covered(a,b,L):
    if L==1 or L%15 in (7,13): return True
    if L>=16 and L%15==1 and (a%2==0 or b%2==0): return True
    if L>=4:
        h=(L-1)//3; d=(h+1)//2
        if any(z>=d and (z-d)%2==0 for z in (a,b)): return True
    return False
for ordered in (True,False):
    op=cov=0
    for L in range(1,41):
        if L%3!=1: continue
        for a in range(0,31):
            for b in range(0,31):
                if not ordered and a>b: continue
                if abs(a-b) in (0,2): continue
                op+=1; cov+=covered(a,b,L)
    print("ordered" if ordered else "unordered", "open",op,"covered",cov)
unc=sorted({(min(a,b),max(a,b),L) for L in range(1,41) if L%3==1 for a in range(31) for b in range(31) if abs(a-b) not in (0,2) and not covered(a,b,L)}, key=lambda t:(sum(t),t))
print("smallest uncovered:",unc[:8])
