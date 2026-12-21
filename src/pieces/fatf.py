# fatf.py < fam output with ALL=1: for each tree, over all lines: which leaf-bearing dots (named by number of leaves) have a leaf peeling alone, and which are served at all by singles
import sys,collections
def rep(t,L):
    if not t: return
    n=len(L[0])+1; c=collections.Counter()
    for E in L:
        A=collections.defaultdict(list)
        for a,b in E: A[a].append(b); A[b].append(a)
        s=[]
        for y in range(1,n):
            if len(A[y])==1 and A[y][0]:
                w=A[y][0]; e=abs(w-y)
                if all((a<y<b)==(b-a>e) for a,b in E if y not in (a,b)): s.append((w,len([z for z in A[w] if len(A[z])==1])))
        c[tuple(sorted(k for w,k in set(s)))]+=1
    print(t,'lines',len(L),'dots with a leaf alone (by leaf count):',dict(c))
t=None;L=[]
for l in sys.stdin:
    if l[0]=='(': rep(t,L); t=l.split()[0]; L=[]
    elif l.strip(): L.append([tuple(map(int,e.split('-'))) for e in l.split()])
rep(t,L)
