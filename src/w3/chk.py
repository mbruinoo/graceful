# chk.py < w3beam output: checks every FOUND line from the definition: graceful, v on 0, some leaf not on v whose removal (slots closed) leaves a graceful line.
# prints counts; with -y also "TREE slot-of-y slot-of-p" ; with -o the open trees.  Status words FOUND NO OPEN pass through.
import sys
from collections import Counter
def par(s):
    st=[];p=[]
    for c in s:
        if c in '([': p.append(st[-1] if st else -1); st.append(len(p)-1)
        else: st.pop()
    return p
def tree(s,y):       # code with node number y (or the marked node) marked; the same code = leaves alike
    st=[];i=-1
    for c in s:
        if c in '([': i+=1; st.append([(i==y) if y is not None else c=='[',[]])
        else:
            q=st.pop(); t=('[' if q[0] else '(')+''.join(sorted(q[1]))+')'
            if st: st[-1][1].append(t)
            else: return t
def leaves_off(p,x):
    m=len(p);k=Counter(p[1:]);r=[]
    if x[0]!=0 or sorted(x)!=list(range(m)) or sorted(abs(x[i]-x[p[i]]) for i in range(1,m))!=list(range(1,m)): return None
    for y in range(1,m):
        if y not in k and p[y]!=0:
            z=[a-(a>x[y]) for a in x]
            if sorted(abs(z[i]-z[p[i]]) for i in range(1,m) if i!=y)==list(range(1,m-1)): r.append(y)
    return r
if __name__=='__main__':
    C=Counter()
    for l in sys.stdin:
        t=l.split(); 
        if len(t)<3: continue
        k=t[2]; C[k]+=1
        if k=='FOUND':
            r=leaves_off(par(t[0]),list(map(int,t[3:])))
            if '[' in t[0]: r=[y for y in r or [] if tree(t[0],y)==tree(t[0],None)]
            C['ok' if r else 'BAD']+=1
            if '-y' in sys.argv: print(t[0],r)
        elif '-o' in sys.argv: print(t[0])
    print(dict(C),file=sys.stderr)
