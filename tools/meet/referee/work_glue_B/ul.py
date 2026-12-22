# ul.py < "tag code" lines : for UL with a leaf on the end. For every tree (repeats removed), every leaf l up to symmetry: "TREE# code of T-l rooted at the neighbour of l".
# ul.py -sum FILE.p : summary of plines output on such a file: trees, trees with a good leaf, trees with every leaf refuted by a full search, undecided trees.
import sys
if len(sys.argv)>1:
    t={}
    for l in open(sys.argv[2]):
        q=l.split()
        if q[1]=='skipped':continue
        g=t.setdefault(q[0],[0,0,0]);g[0 if int(q[3]) else 1 if q[4]=='1' else 2]+=1
    ok=[i for i in t if t[i][0]];ref=[i for i in t if not t[i][0] and not t[i][2]]
    print(sys.argv[2],'trees',len(t),'with a good leaf',len(ok),'refuted',len(ref),ref[:5],'undecided',len(t)-len(ok)-len(ref),'| fewest good leaves',min(t[i][0] for i in t));sys.exit()
def parse(s):
    A=[];st=[]
    for c in s:
        if c=='(':
            v=len(A);A.append([])
            if st:A[v].append(st[-1]);A[st[-1]].append(v)
            st.append(v)
        else:st.pop()
    return A
def code(A,v,p=-1):return '('+''.join(sorted(code(A,u,v) for u in A[v] if u!=p))+')'
seen=set();i=0
for l in sys.stdin:
    A=parse(l.split()[-1]);o={code(A,A[v][0],v) for v in range(len(A)) if len(A[v])==1};k=min(code(A,v) for v in range(len(A)) if len(A[v])==1)
    if k in seen:continue
    seen.add(k);i+=1
    for x in sorted(o):print(i,x)
