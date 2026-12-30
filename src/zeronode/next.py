"""Part D: the pairs (longest edge uv, next longest uw) that never occur, from second's list. python3 next.py DIR sizes...
u carries 0, v carries n-1, w carries n-2 (x -> n-1-x gives the other case). Lines 'N A B C': A = u's side, B = v's side, C = the branch at w."""
import sys, collections
def parse(s):
    st=[[]]
    for c in s:
        if c=='(': st.append([])
        else: x=st.pop(); st[-1].append(x)
    return st[0][0]
def diam(t):
    best=0
    def h(x):
        nonlocal best
        d=sorted([h(c)+1 for c in x]+[0,0])[::-1]; best=max(best,d[0]+d[1]); return d[0]
    h(t); return best
for n in map(int,sys.argv[2:]):
    cnt=collections.Counter(); diams=collections.Counter(); ex={}
    for l in open(f'{sys.argv[1]}/no{n}'):
        if l[0]!='N': continue
        A,B,C=map(parse,l.split()[1:])
        deg={}  # even-degree nodes, named by role
        ev=[]
        def walk(x,name,up):
            if (len(x)+up)%2==0: ev.append(name)
            for c in x: walk(c,'-',1)
        rest=list(A); rest.remove(C)
        if (len(A)+1)%2==0: ev.append('u')
        for c in rest: walk(c,'-',1)
        walk(C,'w',1); walk(B,'v',1)
        S=set(ev); roles=sorted(ev)
        law = (n%2==0 and roles==['v','w']) or (n%2==1 and roles in (['w'],['u','v','w']))
        T=list(A)+[B]; d=diam(T)
        leaf = 'w leaf' if not C else 'w not leaf'
        cnt['parity law' if law else 'other']+=1
        if not law:
            diams[d]+=1; cnt[leaf]+=1
            ex.setdefault(d,[]).append(l.strip())
    print(n,dict(cnt),'diameter:',dict(sorted(diams.items())))
    for d in sorted(ex):
        if d>=6: print('   diam',d,len(ex[d]),ex[d][:3])
