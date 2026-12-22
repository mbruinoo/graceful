# grow.py SEC ADD < rows T' ([..] = p): every hub (node with 2 or more leaves, not v, not p) gets up to ADD more leaves, one or two hubs at a time.
# exact: is there a line of T with y and another legal leaf both alone?  if not: list all lines with y alone, test pairs.
import sys,subprocess,re,itertools; sys.path.insert(0,'src/ready'); sys.path.insert(0,'src/w3')
from concurrent.futures import ThreadPoolExecutor
from chk import par; from onestep import steps
O='src/ready/out/'; sec=float(sys.argv[1]); add=int(sys.argv[2])
def parse(s):
    kids=[];st=[];p=0
    for c in s:
        if c in '([':
            kids.append([]); u=len(kids)-1
            if st: kids[st[-1]].append(u)
            if c=='[': p=u
            st.append(u)
        else: st.pop()
    return kids,p
def code(k,u,p,y=None,a=None):
    s=''.join(sorted((code(k,c,p,y,a) for c in k[u]),key=lambda q:(-len(q),q)))
    if u==y: return '[]'
    if u==a: return '{}'
    return ('['+s+']') if (u==p and y is None) else '('+s+')'
def variants(s):
    k,p=parse(s); H=[u for u in range(1,len(k)) if u!=p and sum(not k[c] for c in k[u])>=2]; out={s}
    for r in (1,2):
        for hs in itertools.combinations(H,r):
            for ad in itertools.product(range(1,add+1),repeat=r):
                q=[list(x) for x in k]
                for h,a in zip(hs,ad):
                    for _ in range(a): q.append([]); q[h].append(len(q)-1)
                out.add(code(q,0,p))
    return out
def job(s):
    k,p=parse(s); y=len(k); k.append([]); k[p].append(y); pr={c:u for u in range(len(k)) for c in k[u]}
    L=set()
    for z in range(1,y):
        if k[z]: continue
        if pr[z]==0 and len(k[0])<=3: continue
        if pr[z]==p and len(k[p])<=2: continue
        L.add(code(k,0,p,y,z))
    unk=False
    for t in L:
        r=subprocess.run([O+'find','first',str(sec)],input=t+'\n',capture_output=True,text=True,env={'OMP_NUM_THREADS':'1'}).stdout.split()
        if 'YES' in r[1]: return s,'leaf',0
        if 'NO' not in r[1]: unk=True
    try: o=subprocess.run([O+'jhub'],input=s,capture_output=True,text=True,env={'FULL':'1'},timeout=sec*3).stdout.split('\n')
    except subprocess.TimeoutExpired: return s,'time',0
    best=None;cnt=0;order=['pair 1 node','pair 2 nodes','none',None]
    kk,_=parse(s);n=len(kk)
    for l in o:
        w=l.split()
        if not w or w[0]!='L': continue
        cnt+=1; pos={0:0}; lv={}
        for a in w[2:]:
            if a in('H','P'): break
            f=a.split(':')
            if f[0]=='L': lv.setdefault(int(f[1]),[]).append(int(f[2]))
            else: pos[int(f[0])]=int(f[2])
        H=int(w[w.index('H')+1]);P=int(w[w.index('P')+1]);yS=int(w[1]);used=set(pos.values())|{yS}|{b for q in lv.values() for b in q}
        lv.setdefault(H,[]).extend(b for b in range(n+1) if b not in used)
        # back to a code in preorder with y marked
        def rec(u):
            if u=='y': return '[]',[yS]
            c='(';xs=[pos[u] if u in pos else None]
            for v in kk[u]:
                if v in pos or kk[v]: a,b=rec(v);c+=a;xs+=b
                else: c+='()';xs.append(lv[u].pop())
            if u==P: c+='[]';xs.append(yS)
            return c+')',xs
        t,x=rec(0); r=steps(t,x)
        if r=='leaf': return s,'leaf?',cnt
        if best is None or order.index(r)<order.index(best): best=r
        if best=='pair 1 node': break
    return s,('? ' if unk else '')+str(best),cnt
if __name__=='__main__':
    S=set()
    for l in sys.stdin: S|=variants(l.split()[0])
    S=sorted(S,key=len); from collections import Counter; C=Counter()
    with ThreadPoolExecutor(4) as ex:
        for s,r,c in ex.map(job,S):
            C[r]+=1
            if r!='leaf': print(s,'|',r,'|',c,flush=True)
    print(C)
