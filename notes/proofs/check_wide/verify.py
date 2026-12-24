"""Second look at base.cpp, sharing no code with it. Demands and tight shapes are written out again from section 2 of the text.
verify.py lists out/bN.txt < output of lists   : unsettled demands of base.cpp = allowed demands met by no labelling of the complete list
verify.py dump < LAB lines of base.cpp (DUMP=1) : every labelling checked from the definition; every allowed demand of those words met"""
import sys,re,collections
def tree(w):
    L=len(w);side=[i%2 for i in range(L)];step=list(range(L));E=[(i,i+1) for i in range(L-1)];lf={}
    for i in range(L):
        if w[i]=='1': lf[i]=len(side);E.append((i,len(side)));side.append(1-i%2);step.append(i)
    return L,side,step,E,lf
def shapes(w,v,L,lf):
    """(shape, first run step, run length) at the left end, by pattern matching"""
    r=[]
    if v==lf.get(0):
        m=re.fullmatch(r'1(0{0,2})(1+)[01]',w)
        if m: r.append(('A',1,len(m[1])))
    if v==0 and w[0]=='0':
        m=re.fullmatch(r'0(0{1,2})1+[01]',w)
        if m: r.append(('B',1,len(m[1])))
    if v==lf.get(1):
        m=re.fullmatch(r'[01]1(0{1,2})1+[01]',w)
        if m: r.append(('C',2,len(m[1])))
    if v==1 and re.fullmatch(r'[01]001+[01]',w): r.append(('D',2,1))
    return r
def allowed(w,v,t,f,l):
    """f, l = None or (parity, 'first' or 'last' : the five places that are forbidden)"""
    L,side,step,E,lf=tree(w);S=[side.count(0),side.count(1)];known={}
    two=[i for i in range(L) if (w[i]=='1' if i in(0,L-1) else w[i]=='0')]
    known[v]=t%2
    if f: known[0]=f[0]
    if l: known[L-1]=l[0]
    rw=w[::-1];rl=tree(rw)[4];rv=L-1-v if v<L else rl[L-1-step[v]]
    for back in(0,1):
        for sh,st,r in shapes(rw if back else w,rv if back else v,L,rl if back else lf):
            wish=l if back else f
            for turned in(0,1):
                if (S[side[v]]-1-t if turned else t)!=0: continue
                ws=wish;endnode=L-1 if back else 0
                if ws and turned: ws=((S[side[endnode]]-1-ws[0])%2,'last' if ws[1]=='first' else 'first')
                put={}
                if sh=='A': put={0:0,**{st+i:1 for i in range(r)}}
                if sh=='B': put={st+i:i for i in range(r)}
                if sh=='C':
                    if (r==1 and ws==(1,'last')) or (r==2 and ws[1]=='last'): continue
                    put={st+i:1 for i in range(r)}
                if sh=='D':
                    if ws==(0,'last'): continue
                    put={2:0}
                for q,p in put.items():
                    q=L-1-q if back else q
                    known[q]=(S[side[q]]-1-p if turned else p)%2
    if any(x not in known for x in two): return True
    return (sum(known[x] for x in two)+(S[0]-1)*(S[1]-1))%2==0
def wishes(own): return [None] if own else [(p,z) for z in('first','last') for p in(0,1)]
def demands(w):
    L,side,step,E,lf=tree(w)
    for v in range(len(side)):
        for t in range(side.count(side[v])):
            for f in wishes(step[v]==0):
                for l in wishes(step[v]==L-1): yield v,t,f,l
def sat(p,S,z): return p%2==z[0] and (p>=5 if z[1]=='first' else p<S-5)
def metset(w,labs):
    L,side,step,E,lf=tree(w);S=[side.count(0),side.count(1)];n=len(side);m=set()
    for p in labs:
        assert sorted(p[a]+p[b] for a,b in E)==list(range(n-1))
        for s in(0,1): assert sorted(p[x] for x in range(n) if side[x]==s)==list(range(S[s]))
        for q in(p,[S[side[x]]-1-p[x] for x in range(n)]):
            F=[z for z in wishes(False) if sat(q[0],S[0],z)];G=[z for z in wishes(False) if sat(q[L-1],S[side[L-1]],z)]
            for v in range(n):
                for f in([None] if step[v]==0 else F):
                    for l in([None] if step[v]==L-1 else G): m.add((v,q[v],f,l))
    return m
code=lambda z:-1 if z is None else z[0]+2*(z[1]=='last')
labs=collections.defaultdict(list)
for x in sys.stdin:
    if '|' in x: w,p=x.split('|');labs[w.split()[-1]].append(list(map(int,p.split())))
if sys.argv[1]=='lists':
    bad=set()
    words=set()
    for x in open(sys.argv[2]):
        q=x.split()
        if q[0]=='BAD': bad.add((q[1],)+tuple(map(int,q[2:6])))
mine=set();nl=nd=na=ex=0
for w,ls in labs.items():
    m=metset(w,ls);nl+=len(ls)
    for d in demands(w):
        nd+=1;ok=allowed(w,*d)
        if ok:
            na+=1
            if d not in m: mine.add((w,d[0],d[1],code(d[2]),code(d[3])))
        elif d in m: ex+=1
print('words',len(labs),'labellings',nl,'demands',nd,'allowed',na,'excluded but met',ex,'allowed and not met',len(mine))
if sys.argv[1]=='lists': print('same list as base.cpp:',mine==bad,len(bad))
