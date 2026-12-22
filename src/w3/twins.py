# twins.py SEC < trees with y marked [] : for a hub too big for the search.  Takes leaves of y's node away (keeps j = 1, 2, 4, 8), finds a line there with hubcp, then puts them back one by one
# beside y (sibling lemma, README 28), y still coming off alone.  Output as w3beam; the final line is what chk.py checks.
import sys; from hubcp import job,parse
def grow(s):
    par,mk=parse(s); p=par[mk]; ch=set(par); tw=[i for i in range(1,len(par)) if par[i]==p and i not in ch and i!=mk]
    for j in (1,2,4,8,12):
        keep=[i for i in range(len(par)) if i not in tw[j:]]; idx={o:k for k,o in enumerate(keep)}
        kids={o:[c for c in keep if c and par[c]==o] for o in keep}
        def code(u): return ('[' if u==mk else '(')+''.join(code(c) for c in kids[u])+(']' if u==mk else ')')
        r=job((code(0),sec)).split()
        if r[2]!='FOUND': continue
        x=dict(zip(keep,map(int,r[3:])))         # nodes stay in the order of the name
        for t in tw[j:]:
            y=x[mk]; new=y+1 if x[p]<y else y     # the twin goes on the side of y away from p
            for o in x:
                if x[o]>=new: x[o]+=1
            x[t]=new
        return f'{s} 0s FOUND '+' '.join(str(x[i]) for i in range(len(par)))
    return f'{s} 0s OPEN'
sec=float(sys.argv[1])
for s in sys.stdin.read().split(): print(grow(s),flush=True)
