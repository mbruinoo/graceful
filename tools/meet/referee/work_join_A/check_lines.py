# check_lines.py < finder output "TREE time FOUND slots": the referee's own check of a ready line, from the definitions.  Only y (marked []) counts, or a leaf the finder lists in its place
# with the same marked tree.  Prints how many lines are right.
import sys
def tree(s):
    st=[];P=[];y=None
    for c in s:
        if c in '([':
            if c=='[': y=len(P)
            P.append(st[-1] if st else -1); st.append(len(P)-1)
        else: st.pop()
    return P,y
def code(P,y):
    K=[[] for _ in P]
    for i in range(len(P)-1,-1,-1):
        s=('[%s]' if i==y else '(%s)')%''.join(sorted(K[i]))
        if i: K[P[i]].append(s)
    return s
ok=bad=0
for l in sys.stdin:
    a=l.split()
    if len(a)<4 or a[2]!='FOUND': continue
    P,y=tree(a[0]); x=list(map(int,a[3:])); n=len(P); good=x[0]==0 and sorted(x)==list(range(n)) and sorted(abs(x[i]-x[P[i]]) for i in range(1,n))==list(range(1,n)); hit=False
    if good:
        for z in range(1,n):
            if z in P[1:]: continue
            w=[s-(s>x[z]) for s in x]
            if sorted(abs(w[i]-w[P[i]]) for i in range(1,n) if i!=z)==list(range(1,n-1)) and code(P,z)==code(P,y): hit=True; break
    ok+=hit; bad+=not hit
print('ready lines right',ok,'wrong',bad)
