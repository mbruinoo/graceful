"""python3 -I check_rows.py FILE [PART PARTS]: every row of FILE tested from the definition (no search), with a tree builder of its own.
B p word q 1 numbers: sites in turn (spine node, then each branch followed by its leaves); numbers from 0 in each colour; the edge sums must be 0..m-1 once each,
the first spine node has number p, the last one is q places from the top of its colour.   T S word q 1 numbers: the same after one more spine node (the cap), whose number is free."""
import sys
H=dict(zip("0123456789abcde",[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3),(1,),(2,),(3,),(0,),()]))
def ok(k,p,w,q,f):
    if k=="T": w="e"+w
    E=[]; col=[]; last=None; n=0
    for c in w:
        s=n; n+=1; col.append(0 if last is None else 1-col[last])
        if last is not None: E.append((last,s))
        for j in H[c]:
            b=n; n+=1; col.append(1-col[s]); E.append((s,b))
            for _ in range(j): E.append((b,n)); col.append(col[s]); n+=1
        last=s
    if len(f)!=n: return False
    for c in (0,1):
        x=sorted(f[v] for v in range(n) if col[v]==c)
        if x!=list(range(len(x))): return False
    if sorted(f[a]+f[b] for a,b in E)!=list(range(n-1)): return False
    return (k=="T" or f[0]==int(p)) and col.count(col[last])-1-f[last]==int(q)
P,N=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,1); good=bad=0
for i,l in enumerate(open(sys.argv[1])):
    if i%N!=P: continue
    k,p,w,q,g,*f=l.split()
    if g!="1": continue
    if ok(k,p,w,q,list(map(int,f))): good+=1
    else: bad+=1; print("WRONG",l[:80])
print("rows",good+bad,"wrong",bad)
