# fam.py KIND ... : designed trees, as parenthesis codes rooted at a dot of largest degree (every such dot, up to symmetry). TREES = path of the trees binary.
#  reg D K      every inner dot has degree exactly D, all inner trees on K dots (n = K*D - 2K + 2 + K ... )
#  reg2 D K     the same with every leaf pushed out by one dot (legs of 2 edges), n = K + 2*(K*D-2K+2)
#  mix D K CNT SEED   inner dots have degree D or D-1 at random, at least two of degree D, inner tree random on K dots
#  core C LO HI the rooted trees on C dots with no leaf on the root, plus just enough spares to make the root largest, total size LO..HI
#  cat K D CNT SEED   caterpillar: heavy dot at the end of a spine of K dots, other spine dots of degree at most the heavy one's, D
#  lob K D CNT SEED   the same with legs of 1 or 2 edges
#  skel K D     every tree on K dots, every dot given no leaf, one leaf, or leaves up to degree D-1 or D; all such trees whose largest degree is D
#  deep LO HI     v with just enough spares to be largest and one stem of 1..4 edges to a dot u carrying different branches (stars of 0..5 leaves, bare legs of 2..4 edges, stars on a 2-edge stem), LO..HI dots, three branches or more on u
#  bin H        complete binary-like trees: every inner dot D = 3, or root of degree 2, height H, also with one leaf or cherry missing
#  kill NMAX    the killer trees of src/mine/universal.py, all dots of largest degree
import sys,random,subprocess,os
def code(A,v,p=-1): return '('+''.join(sorted(code(A,u,v) for u in A[v] if u!=p))+')'
def parse(s):
    A=[];st=[]
    for c in s:
        if c=='(':
            v=len(A);A.append([])
            if st:A[v].append(st[-1]);A[st[-1]].append(v)
            st.append(v)
        else:st.pop()
    return A
out=set()
def emit(A,tag,only=None):
    D=max(map(len,A))
    for v in range(len(A)):
        if len(A[v])==D and (only is None or v==only):
            c=code(A,v)
            if c not in out:out.add(c);print(tag,c)
def add(A,v):A.append([v]);A[v].append(len(A)-1);return len(A)-1
def trees(n,m):return subprocess.run([os.environ['TREES'],str(n),m],capture_output=True,text=True).stdout.split()
def prand(k,D,R):
    A=[[]]
    while len(A)<k:
        v=R.choice([v for v in range(len(A)) if len(A[v])<D]);add(A,v)
    return A
k=sys.argv[1];a=list(map(int,sys.argv[2:]))
if k in('reg','reg2'):
    for s in trees(a[1],'f'):
        A=parse(s)
        if max(map(len,A))>a[0]:continue
        for v in range(a[1]):
            while len(A[v])<a[0]:
                x=add(A,v)
                if k=='reg2':add(A,x)
        emit(A,f'{k}_{a[0]}.{a[1]}')
if k=='mix':
    R=random.Random(a[3])
    for _ in range(a[2]):
        A=prand(a[1],a[0],R);d=[max(len(x),a[0]-R.randint(0,1)) for x in A]
        for v in range(a[1]):
            while len(A[v])<d[v]:add(A,v)
        if sum(len(x)==a[0] for x in A)>1:emit(A,f'mix{a[0]}.{a[1]}')
if k=='core':
    for s in trees(a[0],'r'):
        A=parse(s)
        if any(len(A[u])==1 for u in A[0]):continue
        D=max(map(len,A));need=D-len(A[0])
        if need>0 and a[1]<=a[0]+need<=a[2]:
            for _ in range(need):add(A,0)
            emit(A,f'core{a[0]}+{need}',0)
if k in('cat','lob'):
    R=random.Random(a[3])
    for _ in range(a[2]):
        A=[[]]
        for i in range(1,a[0]):add(A,i-1)
        for v in range(a[0]):
            d=a[1] if v==0 else R.randint(2 if v<a[0]-1 else 1,a[1])
            while len(A[v])<d:
                x=add(A,v)
                if k=='lob' and R.random()<.5:add(A,x)
        emit(A,k,0)
if k=='skel':
    from itertools import product
    for s in trees(a[0],'f'):
        B=parse(s)
        for q in product((0,1,2,3),repeat=a[0]):
            A=[list(x) for x in B]
            for v in range(a[0]):
                want=len(B[v])+q[v] if q[v]<2 else a[1]-3+q[v]
                while len(A[v])<want:add(A,v)
            if max(map(len,A))==a[1]:emit(A,f'skel{a[0]}.{a[1]}')
if k=='deep':
    from itertools import combinations
    B=['()']+['('+'()'*i+')' for i in range(1,6)]+['((()))','(((())))','((()()))','((()())())','((())())','((())(()()))']
    for r in range(3,6):
        for q in combinations(B,r):
            for L in range(1,5):
                A=parse('('+'('*L+''.join(q)+')'*L+')');D=max(map(len,A))
                if a[0]<=len(A)+D-1<=a[1]:
                    while len(A[0])<D:add(A,0)
                    emit(A,f'deep{L}.{r}',0)
if k=='bin':
    for rd in (2,3):
        def b(h,m=None):
            return '()' if h==0 else '('+b(h-1)*2+')'
        s='('+b(a[0]-1)*rd+')';A=parse(s);emit(A,f'bin{rd}.{a[0]}')
        x=len(A)-1
        B=parse(s[:s.rindex('()')]+s[s.rindex('()')+2:]);emit(B,f'bin{rd}.{a[0]}-1')
        B=parse(s[:s.rindex('()()')]+s[s.rindex('()()')+4:]);emit(B,f'bin{rd}.{a[0]}-2')
if k=='kill':
    for l in subprocess.run([sys.executable,os.environ['KILL'],str(a[0])],capture_output=True,text=True).stdout.splitlines():
        t,n,e=l.split('\t');A=[[] for _ in range(int(n))]
        for x in e.split():
            p,q=map(int,x.split('-'));A[p].append(q);A[q].append(p)
        emit(A,t)
