# an.py FILE: per size, trees on which some piece / every piece of each type has a universal restriction; trees saved by no piece
import sys, collections
T=collections.defaultdict(lambda: collections.defaultdict(list))
def plain(t): return t.replace('[','(').replace(']',')')
def canon(t):
    st=[[]]
    for ch in t:
        if ch in '([': st.append([])
        else:
            k=sorted(st.pop(),reverse=True); st[-1].append('('+''.join(k)+')')
    return st[0][0]
for l in open(sys.argv[1]):
    n,t,c,k,b,nU,ok=l.split()[:7]; T[int(n),canon(t)][c].append((int(b),int(k),t,int(nU),int(ok)))
for n in sorted({x[0] for x in T}):
    tr=[x for x in T if x[0]==n]; o=[f'n={n} trees {len(tr)}']
    for c in 'eabcd':
        s=sum(any(p[0]==3 for p in T[x][c]) for x in tr); e=sum(all(p[0]==3 for p in T[x][c]) for x in tr); o.append(f'{c}: some {s} all {e}')
    for S in ('e','ad','ac','eac','ab','cb','eabcd'):
        bad=[x[1] for x in tr if not any(p[0]==3 for c in S for p in T[x][c])]; o.append(f'none of {S} {len(bad)} {" ".join(sorted(bad)[:3])}')
    print(' | '.join(o))
    # share of universal lines whose restriction is universal, d and c
    for c in 'cd':
        v=[p[4]/p[3] for x in tr for p in T[x][c]]; 
        if v: print('    share of universal lines that restrict,',c,round(sum(v)/len(v),3))
